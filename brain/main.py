import time
import subprocess
import requests
import shutil

METRICS_URL = "http://localhost:8081/"
THRESHOLD = 50
BAD_COUNT = 0

def run(cmd):
    print(f"> {cmd}")
    subprocess.run(cmd, shell=True, cwd=r"C:\Users\Suman Sahu\argocd-Project\guardin")

print("Guardian Brain Started - Watching...")

while True:
    try:
        r = requests.get(METRICS_URL, timeout=5)
        text = r.text
        if "100%" in text:
            error = 100
        else:
            error = 0
        print(f"Error Rate: {error}%")

        if error > THRESHOLD:
            BAD_COUNT += 1
            print(f"BAD detected! Count: {BAD_COUNT}/2")
            if BAD_COUNT >= 2:
                print("ROLLBACK TRIGGERED! Copy GOOD file over BAD live file...")
                live_file = r"C:\Users\Suman Sahu\argocd-Project\guardin\demo-app\k8s\rollout.yml"
                with open(live_file, "r") as f:
                  content = f.read()
                content = content.replace("demo-app:v2", "demo-app:v1")
                with open(live_file, "w") as f:
                  f.write(content)
                print("Fixed rollout.yml - Changed v2 -> v1")
                run(r"git add demo-app/k8s/rollout.yml")
                run(r'git commit -m "brain - auto rollback rollout v2 to v1" ')
                run(r"git push origin main")                
                print("Rollback pushed! ArgoCD will sync in 30 sec.")
                with open("brain/history.log", "a") as f:
                  f.write(f"Rollback Done - BAD v2 -> GOOD v1 - {time.ctime()}\n")
                print("ALERT: Rollback Done!")
                BAD_COUNT = 0
        else:
            BAD_COUNT = 0
            print("App is GOOD")

    except Exception as e:
        print(f"Cannot reach app - {e}")

    time.sleep(10)