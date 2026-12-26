# real Juju errors and how to fix them
ISSUES = [
    {
        "id": "snap-cgroup",
        "match": ["is not a snap cgroup"],
        "diagnosis": "Juju can't run in this session, usually because you switched user with sudo su.",
        "fix": ["Log out, then log in directly as the user you want"],
    },
    {
        "id": "controller-exists",
        "match": ["a controller called", "already exists"],
        "diagnosis": "A controller with this name is already on the cluster, often left over from a failed bootstrap.",
        "fix": ["juju bootstrap <your-cloud> <a-new-name>"],
    },
]