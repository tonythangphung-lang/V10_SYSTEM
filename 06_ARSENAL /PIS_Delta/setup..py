# 1. Cài đặt dependencies
npm install

# 2. Development mode
npm run start  # Chạy cả frontend và backend

# 3. Build production
npm run build

# 4. Deploy lên server
scp -r dist/* user@server:/var/www/deltagrading
scp -r db.json user@server:/home/deltagrading

# 5. Start production server
ssh user@server "pm2 start server.js --name deltagrading"
