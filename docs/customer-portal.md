# Customer and staff support portals

- `/` is the welcome page. `/customer/login` serves customers; `/staff/login` serves staff. The staff dashboard is at `/staff/dashboard`.
- Customers can request an account, create tickets, filter their own ticket list and exchange messages with support. Internal staff notes are separate.
- Administrators verify identities before approving account requests. No email is sent automatically. Review entries from the staff dashboard.
- The admin Security Demo uses fictional events and does not attempt a real sign-in.
- Optional Jenkins checks are disabled by default. To enable them, configure `FIVEOPS_JENKINS_HOST` with a trusted HTTPS hostname, `FIVEOPS_JENKINS_JOB` if the job is not `FiveOps-Pipeline`, and optionally a paired read-only `FIVEOPS_JENKINS_USER` and `FIVEOPS_JENKINS_TOKEN`. Keep credentials out of the repository. The panel cannot trigger builds or deployments.
- This change does not deploy the application or alter the Jenkinsfile, deployment configuration, production access or any existing ticket data.
