from locust import HttpUser, task, between
import random
class TaskUser(HttpUser):
    wait_time = between(1, 3)
    @task(3)
    def create_task(self):
        payload = {
            "title": f"Task {random.randint(1000, 9999)}",
            "description": "Load test task",
            "status": random.choice(["pending", "working", "finished"]),
            "priority": random.randint(1, 10)
        }
        self.client.post("/tasks/", json=payload)
    @task(2)
    def get_tasks(self):
        self.client.get("/tasks/")
    @task(1)
    def get_top_tasks(self):
        self.client.get("/tasks/top/5")
    @task(1)
    def search_tasks(self):
        self.client.get("/tasks/search/?query=test")