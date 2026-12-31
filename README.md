# 🚀 Self-Healing AI DevOps - Auto Rollback System

> App goes BAD -> AI Brain detects -> Auto Rollback to GOOD in 30 seconds.
> No Human Needed. Built for FAANG DevOps Interviews.

## 📝 Description

This project is a Self-Healing DevOps System. In real production, when a developer deploys a bad version, the whole application goes down and users face errors. Normally a DevOps engineer has to manually check alerts, logs and rollback. That takes 30 to 60 minutes and causes loss of money and trust.

In this project, I automated that full process. I created a demo Flask application with two versions. Version v1 is GOOD and Version v2 is BAD. When v2 is deployed by mistake, Prometheus collects the health metrics, my Python Brain checks the health every 10 seconds, detects BAD status, and automatically triggers Argo Rollouts to rollback to v1 GOOD version. Grafana shows this full process live in a graph. The system works 24x7 without any human help. This is exactly how big companies like Google, Amazon, Meta and Netflix protect their production.

This project proves I can build GitOps, Monitoring, Automation and Self-Healing together in one real working system.

## 🎯 Problem It Solves

1. Bad deploy breaks production for thousands of users
2. Manual rollback is slow - 30 to 60 minutes
3. Engineer has to stay awake for on-call
4. Company loses money and user trust during downtime

## ✅ Solution

Automatic detection + Automatic rollback in 30 seconds. No human needed.

## 🏗️ Architecture

Developer
    |
    v
  GitHub
    |
    v
Argo Rollouts
    |
    v
Kubernetes Pod (demoapp)
    |
    v
Prometheus (Metrics)
    |
    v
AI Brain (brain.py) --BAD--> Rollback to v1 GOOD
    |
   GOOD
    |
    v
Grafana Dashboard

Flow:
1. Developer pushes v2 BAD image
2. Argo Rollout deploys v2
3. App returns /health = BAD
4. Prometheus scrapes metric
5. Brain checks every 10 sec
6. Brain finds BAD -> kubectl argo rollouts undo
7. App back to v1 GOOD automatically
8. Grafana shows graph going DOWN then UP

## ✨ Features

1. Self-Healing - Auto rollback without human
2. GitOps - Every change goes via GitHub push
3. Live Monitoring - Prometheus + Grafana dashboard
4. Canary Ready - Argo Rollouts for safe deploy
5. Fast Recovery - 30 seconds recovery time
6. Real Production Logic - Same as FAANG uses

## 🛠️ Tech Stack

Python + Flask - Demo App
Docker - Container Image demoapp
Kubernetes - Pod Management
Argo Rollouts - Canary / Rollback
Prometheus - Metrics Collection
Grafana - Live Dashboard
Python Brain - Auto-Decision Logic
GitHub - GitOps Source

## 📁 Project Structure

app.py - Flask App - / , /health
requirements.txt - Flask
Dockerfile - Build demoapp image
rollout.yml - Argo Rollout - v1 GOOD / v2 BAD
brain.py - AI Brain - Check + Auto Rollback
README.md - This file

## 🚀 How To Run - Demo in 2 Minutes

1. Start App
kubectl apply -f rollout.yml
kubectl port-forward svc/demoapp 8080:80
Open: http://localhost:8080 -> Shows v1 GOOD

2. Start Monitoring
kubectl port-forward -n monitoring svc/prometheus-server 9090:80
kubectl port-forward -n monitoring svc/grafana 3000:80

3. Start Brain
$env:GITHUB_TOKEN="your_token"
python brain.py

4. Break The App - Deploy BAD
Change in rollout.yml:
image: demoapp:v1  # GOOD
to
image: demoapp:v2  # BAD

git add rollout.yml
git commit -m "v2 bad deploy"
git push

5. Watch Magic
App: v1 GOOD -> v2 BAD -> v1 GOOD (Auto)
Grafana: Graph falls then recovers
Terminal: BAD detected - Rolling back...

## 🧠 How Brain Works

while True:
    health = requests.get("http://localhost:8080/health")
    if health == "BAD":
        os.system("kubectl argo rollouts undo demoapp")
    time.sleep(10)

Brain Logic: No AI Model Needed - Simple Rule + Automation = Self-Healing.

## 📊 Grafana Dashboard

Panel 1: App Health - 1 = GOOD, 0 = BAD
Panel 2: Pod Status - Running / Crash
Panel 3: Rollback Count

## 🎤 Interview - What To Say

Q: What did you build?
I built a Self-Healing system. If a bad deploy goes to production, my Brain detects it via Prometheus and auto-rollbacks using Argo Rollouts in 30 seconds, without human.

Q: Why Argo Rollouts, not normal Deployment?
Normal Deployment has no canary and slow rollback. Argo gives progressive delivery, pause, and instant undo.

Q: How is this useful for FAANG?
FAANG deploys 1000s times a day. One bad deploy can affect millions. Auto-rollback saves downtime, money, and on-call engineer time.

Q: What did you learn?
I learned GitOps, Kubernetes, Monitoring, Automation and how to think like a Production Engineer, not just write code.

## 👨‍💻 Author
Built for DevOps Interview - 7 Days Project
