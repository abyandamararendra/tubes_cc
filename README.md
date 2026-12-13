# Portal Berita CloudNews.ID (Tubes Cloud Computing)

## 1. Setup Database Server (`vm-db-server`)
```bash
sudo apt update && sudo apt install mysql-server git -y
sudo mysql < schema.sql
sudo sed -i "s/127.0.0.1/0.0.0.0/g" /etc/mysql/mysql.conf.d/mysqld.cnf
sudo systemctl restart mysql
```
Buka Inbound Port **3306** (TCP) dari Source IP `10.0.0.0/24` di Azure Portal -> Networking.

## 2. Setup Web Server (`vm-web-1` dan `vm-web-2`)
```bash
sudo apt update && sudo apt install python3-pip python3-venv git -y
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
sudo DB_HOST="<PRIVATE_IP_VM_DB>" nohup /home/azureuser/portal-berita-cloud/venv/bin/python /home/azureuser/portal-berita-cloud/app.py > app.log 2>&1 &
```
