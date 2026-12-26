# Kubernetes Troubleshooting Guide

## 1. CrashLoopBackOff
CrashLoopBackOff occurs when a container repeatedly starts and crashes.

Troubleshooting:
- Check container logs using kubectl logs <pod-name>.
- Check previous container logs using kubectl logs <pod-name> --previous.
- Verify application configuration and environment variables.
- Check resource limits and memory usage.

## 2. ImagePullBackOff
ImagePullBackOff occurs when Kubernetes cannot pull the container image.

Troubleshooting:
- Verify the image name and tag.
- Check whether the image exists in the container registry.
- Verify image pull secrets.
- Check registry authentication.

## 3. OOMKilled
OOMKilled occurs when a container exceeds its configured memory limit.

Troubleshooting:
- Check pod details using kubectl describe pod <pod-name>.
- Review container memory limits.
- Monitor memory usage.
- Optimize application memory consumption.

## 4. Pending Pod
A pod remains Pending when Kubernetes cannot schedule it onto a node.

Troubleshooting:
- Check pod events using kubectl describe pod <pod-name>.
- Check available CPU and memory on worker nodes.
- Verify node selectors and taints.
- Check PersistentVolumeClaim availability.