create database bank_db;
use bank_db;
create table accounts(
     account_no varchar(20) primary key,
     customer_name varchar(50),
     balance decimal(12,2)
);
create table transactions(
     transaction_id int auto_increment
primary key,     
     account_no varchar(20),
     transaction_type varchar(30),
     amount decimal(12,2),
     transaction_date timestamp default 
current_timestamp,
    balance_after decimal(12,2),
	foreign key (account_no) references 
accounts(account_no)
);
desc transactions;
select * from transactions;
select * from accounts;

     
     
     
     

