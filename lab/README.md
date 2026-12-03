# Local Web Security Lab

The project uses the official DVWA project as the intentionally vulnerable practice target. Run it only inside Docker Desktop on this Mac. The published web port must remain bound to `127.0.0.1` (loopback), which makes it available only on this computer.

The setup script clones DVWA into this ignored lab folder, checks for the safe loopback port binding, then starts its supplied Docker Compose setup. It refuses to start if the expected binding is missing. The upstream project itself warns against putting DVWA on an internet-facing server.

Open `http://localhost:4280` only after the script reports that the containers started. For the project report, capture the setup page and configuration as evidence before doing any controlled exercise. Stop the lab after each session.

Do not use this lab to scan or test any other host, IP address, or website. Do not change the port to listen on all network interfaces.
