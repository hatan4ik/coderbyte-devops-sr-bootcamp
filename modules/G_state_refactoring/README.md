# Module G – Terraform State Refactoring (Advanced Brownfield Skills)

This module provides critical hands-on practice in advanced Terraform state management, a cornerstone skill for senior DevOps and SRE professionals operating in complex, brownfield environments. It focuses on safely importing existing cloud resources and meticulously reshaping Terraform state addresses without incurring service disruption or resource recreation, reflecting real-world operational challenges.

## Table of Contents

1.  [Overview](#overview)
2.  [Labs](#labs)
3.  [Strategic Importance](#strategic-importance)
4.  [Usage Guidelines](#usage-guidelines)
5.  [Operational Safety](#operational-safety)

---

## 1. Overview
The exercises within this module are designed to simulate scenarios where existing infrastructure needs to be brought under Terraform management or where the logical structure of Terraform state requires modification. Mastering these techniques ensures maintainability, prevents configuration drift, and enables safe evolution of complex cloud environments.

## 2. Labs

*   [**Lab 1 – Import Existing S3 Bucket**](./lab1-import-existing-bucket/)
    *   **Objective**: Attach Terraform state to a pre-created AWS S3 bucket and then safely apply hardening configurations without necessitating resource recreation.
    *   **Key Skills**: `terraform import` command, resource addressing, state synchronization.
*   [**Lab 2 – Refactor with `terraform state mv`**](./lab2-move-module-refactor/)
    *   **Objective**: Restructure Terraform configurations by moving resources from a flat layout into a modular design, ensuring state integrity throughout the refactoring process.
    *   **Key Skills**: `terraform state mv` command, module integration, state preservation.

## 3. Strategic Importance
This module directly addresses the prevalent real-world challenge of managing existing, often un-versioned, infrastructure. It teaches:
*   **Working with Existing Infrastructure**: Strategies for integrating operational resources into IaC pipelines.
*   **Managing Technical Debt**: Techniques for gradually bringing legacy systems under modern management practices.
*   **Incremental Improvement**: Methods for evolving infrastructure safely and iteratively.
*   **Risk Mitigation**: Understanding the trade-offs and safe guards during significant infrastructure changes.

## 4. Usage Guidelines

1.  **Environment Setup**: Ensure AWS credentials (via `AWS_PROFILE` or `AWS_REGION` environment variables) are configured. Adjust `backend.hcl` paths within each lab to align with your specific testing environment.
2.  **Step-by-Step Execution**: Follow the detailed instructions provided in the `README.md` within each lab directory. Commands are carefully crafted to minimize the risk of accidental resource recreation.
3.  **State Validation**: Upon completion of each lab, execute `terraform plan` to verify that the Terraform state is accurately aligned with the actual infrastructure and that no unintended changes are pending.

## 5. Operational Safety

*   **Isolation**: Always utilize dedicated demo AWS accounts, S3 buckets, or specific prefixes for these labs. **Under no circumstances should these exercises be conducted against production environments or shared development infrastructure.**
*   **State Backup**: Prior to executing `terraform state mv` or `terraform import` on any production-critical state, a comprehensive backup of the existing Terraform state is mandatory.
*   **Validation Commands**: Prefer using `terraform plan -refresh-only` after state imports or moves. This command specifically refreshes the state against real infrastructure without proposing apply actions, allowing for validation of alignment.
