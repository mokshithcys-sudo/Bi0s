## Bandit level 11->12
Firstly i have displayed the file contets of data.txt using cat command and copied the\
file contents and from the given information in bandit websit the password is rotated by 13\
charqacters, so i have tried decoding it by rot13 command, since the function rot13 is not\
available in users system i have tried with command tr by using the tr command i was able to find it the\
command i have used it was **echo "Gur cnffjbeq vf TEBbmJCB8DlA0zTewHxVQ0JPLxMvDkeA" | tr 'A-Za-z' 'N-ZA-Mn-za-m'**\
The password is **GROozWPO8QyN0mGrjUkID0WCYkZiQxrN**

## Bandit level 12->13
Firstly i have created a temporary directory and a file temp.txt to work on in /temp\
then i have copied the contents in data.txt to a temporary file in /temp directory which i have created\
then first thing i have did is to convert the hexa dump file to normal using command **xxd -r temp.txt > data**\
and i found the file type of the file data then i found out it is a gzip file then i have converted it\
into .gz file and then i have decompressed it using command **gzip -d file.gz**\
upon repeted decompression using **gzip -d** , **bzip2 -d** and **tar xf** i have found the password\
The password is **qQYQiHOBPR8zR61qxYqX45quvihF2uzk**

## Bandit level 13->14 
Firstly i have checked for any files in the home address there is a file named sshkey.private i have\
copied its contents to my local address and saved it intoprivate.key file. Then i have changed its\
permisson to 700 using the chmod command ie **"chmod 700 private.key"** then by using the ssh identity\
command i have logged into the bandit 14th level the command is\
**ssh bandit14@bandit.labs.overthewire.org -p 2220 -i private.key**

## Bandit level 14->15
firstly i found the password for bandit level 14 form /etc/bandit_pass/bandit14 location\
ie **aaWecNkG4FhxJQxz07uiwzVP6bJiYS65** then i have used nc command to connect to localhost at port no\
30000. then after entering the password of bandit level 14 i got the password for bandit level 15\
The password is **pbLYuZtTg4MgaqfJx8jbA9gKKGqM68A7**

## Bandit level 15-16
Firstly i have used ls -la command to find out what all files are present here\
then after using the command openssl s_client for encrypting the password in the form ssl/tls\
i have connected to localhost at port no 30001 the command is **openssl s_client -connect localhost:30001**\
then after entering the password of the current level i got the password for the next level\
The password is **kS0Hf0u5HiXFwKMKFqXvPdOTNGGa0X8V**

## Bandit level 16-17
Firstly i have used ls -la command to find out what all files are present here\
then according to the give details i have used nmap to scan ports from 3100 to 3200 and found out\
that there are 5 open ports in those 5 ports only one port acts like a server ie port no 31790\
after finding that i have used openssl s_client command to connect with the server and entered the\
password of the current level but i didnt got the password or any private key for the next level\
then i found out that since the password is starting with letter k the server is thinking it as an\
interactive command like e for exit q for quit so i have used -quite flag to think as an message and\
not as an interactive command and i got an private key which i have used to open the next level.\

## Bandit level 17-18
Firstly i have used ls -la command to find out all the files and directory then i found two files\
named passwords.new and passwords.old and it is said that one line in these two files does not\
match and it is the passwrod for the next level so i have used grep command to find the unique line\
**grep -F -x -v -f passwords.old passwords.new** here -F means to give text line -x means to give the\
line which matches out of the two files and v for reversing as we want the line which does not match\
after exicuting i got the password\
The password is : **OQxXZjELndr90zuhOTDYBEomI0SZITXI**

## Bandit level 18-19
After entering the password it just logged out back then i have saw that .bashrc was modified by the\
user and then i have tried to log in using different kind of way and they have mentioned that the\
password is in a readme file then the command used is **ssh bandit18@bandit.labs.overthewire.org -p 2220 cat readme**\
Then i have got the password the password is : **KpsOfPkcP7i1FlIExk2QEjyt6dw8dxZI**

## Bandit level 19-20
After connecting to the level i have used ls -la command to know what all files are there and that\
i found an odd file named bandit20-do then i have used file command to find out what kind to file it\
is then i got that it is a setuid file and it is an executable file and i got to know that by exicuting\
this file i can connect to the next level than i have used cat command to display the password to\
print the password for the next level and i have used the command **./bandit20-do cat /etc/bandit_pass/bandit20**\
The password is : **4pIjcunZ0fK2vmp3IwfG8Vf7VhxD6pOA**

## Bandit level 20-21
Firstly i have used ls -la command to find all the files present and found an odd one named suconnect and\
i found out that it is the same type of file of the last level that is setuid then i have used nmap to find\
out open ports present and found out that there are two ports which 1234 and 4444 and 1234 worked in my\
case and tried to connect it and entered the password for the present level and got the password for next\
level The password is : **bW9kBv5WC3P4yoDyf12LSdGuNz5ka6hY**
