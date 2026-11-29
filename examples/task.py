"""Backend example. Keep credentials and durable idempotency keys in your secret/job store."""
import os
from orbitspace import OrbitSpaceClient, models


def main():
    with OrbitSpaceClient(token=os.environ['ORBITSPACE_API_TOKEN'],
                          tenant_id=os.environ['ORBITSPACE_TENANT_ID']) as client:
        task = client.tasks.create(models.CreateTaskRequest(
            workspace_id=os.environ['ORBITSPACE_WORKSPACE_ID'],
            workspace_agent_binding_id=os.environ['ORBITSPACE_WORKSPACE_AGENT_BINDING_ID'],
            input='Summarize the supplied document.',
            idempotency_key=os.environ['ORBITSPACE_JOB_KEY'],
        ))
        result = client.tasks.wait(task.id, timeout=600)
        print(task.id, result.state)  # waiting_input / approval / paused also require handling.


if __name__ == '__main__':
    main()
