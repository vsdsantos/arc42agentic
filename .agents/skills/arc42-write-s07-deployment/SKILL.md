---
name: arc42-write-s07-deployment
description: "Writes arc42 Section 7 (Deployment View): technical infrastructure, hardware, deployment, environments, and software-to-hardware mapping."
---

# Write arc42 Section 7: Deployment View

## Purpose

Describe (1) the technical infrastructure that runs the system (nodes, networks, channels) and (2) how software blocks map to those infrastructure elements. This is a core arc42 section.

## Files

Use `07-Verteilungssicht/07-01-Infrastruktur.md`, with optional files for additional environments.

## Questions for the user

Ask where the system runs (on-premises/cloud/hybrid), which servers/nodes exist, what environments are used, how blocks are deployed (containers/VMs/serverless/PaaS), network topology, scaling approach, block-to-node mapping, and infrastructure quality requirements (availability/redundancy).

## Codebase analysis

Inspect Docker/Kubernetes manifests, Terraform/CloudFormation/Pulumi, CI/CD deployment targets, environment-specific configuration, and autoscaling configuration.

## Template

```markdown
# Deployment View

## Infrastructure Level 1
### Overview diagram
<!-- Show the relevant infrastructure topology. -->

### Rationale and quality attributes
<Why this infrastructure? Which quality requirements does it address?>

### Software-to-infrastructure mapping
| Software block | Infrastructure node | Notes |
|---|---|---|
| <Block> | <Node> | <Instances/resources> |

### Node descriptions
<Type, operating system, resources, and installed runtime/software for each important node>
```

## Best practices

Document the essential topology, justify hardware/infrastructure choices, include all materially different environments, use Level 1 for the overview and Level 2 only as needed, explicitly map blocks to nodes, describe important nodes, and prefer deployment diagrams (UML or Mermaid) over prose alone.

## Cross-references

- **Section 3.2:** Technical context often informs deployment.
- **Section 5:** Map building blocks onto infrastructure.
- **Section 8:** Describe deployment/CI/CD as cross-cutting concepts where appropriate.
