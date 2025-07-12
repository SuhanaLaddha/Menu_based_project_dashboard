import streamlit as st
import paramiko

st.title("Remote Rhel9 Docker Menu App")

rhel_ip=st.text_input("Rhel9 IP Address: ","10.167.24.14")
username=st.text_input("ssh Username","root")
password=st.text_input("ssh Password",type="password")

choice=st.selectbox("Select menu option ",
["1. Launch the container ",
"2. Stop the container",
"3. Remove the container",
"4. Start the container",
"5. List the docker images",
"6. List the containers",
"7. Pull the docker images",
"8. Exit"
]
)
choice_number=choice.split(".")[0]
container_name=""
image_name=""

if choice_number in["1","2","3","4"]:
  container_name=st.text_input("Enter Container Name")
if choice_number == "1":
  image_name=st.text_input("Enter image name: ")
if st.button("Run Docker Command"):
  docker_cmd = f"python3 docker_menu1.py {choice_number}"
  if choice_number == "1" and container_name and image_name:
    docker_cmd += f" {container_name} {image_name}"
  elif choice_number in ["2","3","4"] and container_name:
    docker_cmd += f" {container_name}"
  st.write("Connecting and executing command via ssh......")
  try:
     st.write("Connecting to Rhel9via ssh...")
     ssh=paramiko.SSHClient()
     ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
     ssh.connect(hostname=rhel_ip,
                username=username,
                password=password)
     
     stdin ,stdout, stderr=ssh.exec_command(docker_cmd)
     output = stdout.read().decode()
     error = stderr.read().decode()

     if output:
        st.success("output: ")
        st.text(output)
     if error:
        st.error("Error: ")
        st.text(error)
     ssh.close()
  except Exception as e:
     st.error(f"Failed : {e}")
   
