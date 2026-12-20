## Dockerization

Dockerization is the process of packaging an application along with all its \
dependencies, libraries, configuration files, and runtime environment into a \
Docker container so that it can run consistently on different systems.

And Dockerization does not mean putting all website files into one folder and \
connecting them to a terminal.

It means preparing an environment in which your application and its dependencies \
can run consistently, independently of the host machine's software setup.


### Docker

Docker is an open-source platform used to build, package, run, and manage\
applications inside isolated environments called containers.

In simple terms, Docker allows you to run an application with everything it \
needs without worrying about differences between computers.

Docker uses the host operating system's kernel to run containers, making them \
lightweight compared to traditional virtual machines.

### A. Docker Image
A Docker Image is a read-only template containing the application and its \
required dependencies.

In simple way think of it as a blueprint of the container

### B. Docker Container
A Docker Container is a running instance of a Docker Image.

It provides an isolated environment in which the application executes.

### C. Dockerfile

A Dockerfile is a configuration file containing instructions to build a Docker Image.

It specifies:
- Base image.
- Required packages.
- Application files.
- Working directory.
- Configuration and startup instructions.

### D. Docker Compose
Docker Compose is a tool used to define and manage multiple containers \
through a single YAML configuration file.

For example, a web application may require separate containers for:
- PHP and Apache web server.
- MySQL database.

Docker Compose allows these services to work together.

<img width="800" height="600" alt="image" src="https://github.com/user-attachments/assets/a77e1d96-1676-4e2a-9650-e6e133434ae0" />


## Dockerization vs Virtualization

| Docker | Virtual Machine |
|--|--|
| Uses containers. | Uses virtual machines.|
| Shares the host OS kernel. | Runs a separate guest OS. |
| Lightweight. | Comparatively heavyweight. |
| Faster startup. | Generally slower startup. |
| Uses fewer resources. | Uses more resources. |
| Application-level isolation. | Hardware-level virtualization. |


### Container 

It is a way to **package** application with all necessary dependencies and\
configurations. This make it portable and can be easily shared and moved \
around and makes development and deployment more efficient and easy.

They are stored in a **Container repository** 


## Basic commands in Docker

| Command	| Purpose|
|--|--|
| docker images |	List images |
| docker ps	List | running containers |
| docker compose up -d --build | Build and start services |
| docker compose down	| Stop and remove Compose containers |
| docker exec -it my-database mariadb -u phpuser -p user_management |	Access database |
| docker logs my-website | View website logs |
| docker save -o my-website.tar myproject-website:latest | Export image |
| docker load -i my-website.tar | Import image|
| docker stop (container) | Stop a container |
| docker rm (container) | Remove a container |
| docker rmi (image) | Remove an image |
