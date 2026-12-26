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
    {
        "id": "strict-microk8s",
        "match": ["can only work with strictly confined microk8s"],
        "diagnosis": "Juju's built-in microk8s shortcut only works with the strict version of MicroK8s, but you have the classic version.",
        "fix": [
            "microk8s config | juju add-k8s my-k8s --client",
            "juju bootstrap my-k8s <a-new-name>",
        ],
    },
    {
        "id": "no-api-address",
        "match": ["no controller API addresses"],
        "diagnosis": "Juju can't reach the controller, usually because bootstrap was interrupted before it finished.",
        "fix": [
            "juju unregister <old-name>",
            "juju bootstrap <your-cloud> <a-new-name>",
        ],
    },
    {
        "id": "apparmor-socket",
        "match": ["socket: permission denied"],
        "diagnosis": "Something is blocking your pods from using the network. On strict MicroK8s, it's often AppArmor, a Linux security tool.",
        "fix": [
            "sudo dmesg | grep DENIED",
            "If you see apparmor=\"DENIED\" lines, reinstall MicroK8s with --classic. This deletes everything in your current MicroK8s.",
        ],
    },
    {
        "id": "pending-volume",
        "match": ["binding volumes", "context deadline exceeded"],
        "diagnosis": "Your pod is waiting for storage that isn't being created. The storage service is probably not running.",
        "fix": [
            "microk8s kubectl get pods -A",
            "Check that the hostpath-provisioner pod says Running",
        ],
    },
]