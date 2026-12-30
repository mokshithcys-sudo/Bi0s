## SQL Injection

SQL injection (SQLi) is a web security vulnerability that allows an attacker \
to interfere with the queries that an application makes to its database. \
This can allow an attacker to view data that they are not normally able to retrieve.

## LAB: SQL injection vulnerability in WHERE clause allowing retrieval of hidden data

In this lab we need to perform a basic sql injection that is `'OR1=1--` and the url \
will be `https://0aaa00ea03dfc9f8805367a300280098.web-security-academy.net/filter?category=%27+OR+1=1--`
And the lab will be solved.

## LAB: SQL injection vulnerability allowing login bypass

In this lab we need to bypass a login process using sql injection for that we need\
a username which is already given as `administrator` and in the login page we have\
to enter this as `administrator'--` here `'` will make the variable close and `--`\
will make rest of the code in the line as a comment, and by this process we can solve\
this level.

## LAB: SQL injection UNION attack, determining the number of columns returned by the query


