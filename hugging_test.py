from ai_summary import summarize

title = "Kubernetes Security Best Practices"
content = """
Kubernetes security is critical for modern cloud-native infrastructure.
This article explains RBAC, network policies, pod security standards,
and runtime protection for production clusters.
"""

summary = summarize(title, content)

print("SUMMARY RESULT:")
print(summary)
