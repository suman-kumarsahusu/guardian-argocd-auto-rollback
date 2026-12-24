import time
import subprocess
import requests
import shutil

METRICS_URL = "http://localhost:8081/metrics"
THRESHOLD = 50
BAD_COUNT = 0

def run(cmd):
    print(f"> {cmd}")
    subprocess.run(cmd, shell=True, cwd=r"C:\Users\Suman Sahu\argocd-Project\guardin")

print("Guardian Brain Started - Watching for BAD release...")

while True:
    try:
        r = requests.get(METRICS_URL, timeout=5)
        text = r.text
        error = int(text.split()[1])
        print(f"Error Rate: {error}%")

        if error > THRESHOLD:
            BAD_COUNT += 1
            print(f"BAD detected! Count: {BAD_COUNT}/2")
            if BAD_COUNT >= 2:
                print("ROLLBACK TRIGGERED! Reverting to v1 GOOD...")
                shutil.copy(r"C:\Users\Suman Sahu\argocd-Project\guardin\demo-app\deployment-v2.yml", r"C:\Users\Suman Sahu\argocd-Project\guardin\demo-app\k8s\deployment.yml")
                print("Copied v1 deployment over v2")
                run(r'git add .')
                run(r'git commit -m "brain - auto rollback to v1"')
                run(r'git push')
                print("Rollback pushed! ArgoCD will sync to v1 in 30 sec.")
                break
        else:
            BAD_COUNT = 0
            print("App is GOOD")

    except Exception as e:
        print(f"Cannot reach app - Check port-forward is running? {e}")

    time.sleep(10)