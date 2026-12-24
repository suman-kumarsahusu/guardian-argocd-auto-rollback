import time
import subprocess
import requests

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
                print("ROLLBACK TRIGGERED! Reverting to v1...")
                # Use ONLY old deployment.yml - No v1 file needed
                path = r"C:\Users\Suman Sahu\argocd-Project\guardin\demo-app\k8s\deployment-v2.yml"
                t = open(path).read()
                t = t.replace("demo-app:v2", "demo-app:v1")
                open(path, "w").write(t)
                print("Changed v2 to v1 inside old deployment.yml")
                run(r'git add .')
                run(r'git commit -m "brain - auto rollback to v1"')
                run(r'git push')
                print("Rollback pushed! ArgoCD will sync in 30 sec.")
                break
        else:
            BAD_COUNT = 0
            print("App is GOOD")

    except Exception as e:
        print(f"Cannot reach app - {e}")

    time.sleep(10)