
# Music Aggregator Bot

Music Aggregator Bot is a telegram bot written by me to handle,
and easily maintain music which is shared between my friends.

## Prehistory
Once upon a time, @EmptyMan0 and me started to share each other lots of songs in yandex music.
I started missing them as well as @EmptyMan0. We decided to create a separate group to keep all song in a separate place. 
But you still had to scroll back to find previous songs through songs which you sent,
and the most recent songs which were sent to you, and you still could lose some songs. 
We decided to create a simple bot which collects previous songs into a one message, where you can easily take all songs,
put them into a queue, or whatever you want. But it turned out the bots don't have access to messages in a
group, so, there we decided to handle our own relational database, because I have experience in a database development.
Then statuses of song were added to spit listened and to be listened music.

### Integration with Yandex API
As the most often scenario is sending a song from Yandex Music, the most obvious idea is an artist, and a song name
from yandex music service. Unfortunately, Yandex Music doesn't have an API, but there are external library
[MarshalX](https://github.com/MarshalX/yandex-music-api) which implements API to Yandex Music. Doesn't work from abroad.

### Deployment
Initially, the bot has been deployed to Heroku under free tier. Heroku supported PostgreSQL, and Python. But in December
2022, Heroku stopped supporting free tier for relation databases, and the bot migration to AWS with the same stack.

# Stack
* Python 3.10
* PostgreSQL
* AWS EC2

## Telegram Bot Library
* master - [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
* aiogram - [Aiogram](https://github.com/aiogram/aiogram/tree/master)

## Deployment to AWS

To deploy the bot to AWS, needs to perform the following steps:

1. Create an instance of EC2 in AWS.
2. Connect to the instance using ssh like
```commandline
ssh -i <path to a .pem file> ec2_user@<IP of the instance>
```
3. Install Docker
```commandline
sudo yum install docker
```
4. Install Docker Compose
```commandline
sudo curl -L https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m) -o /usr/local/bin/docker-compose
```
5. Give to docker-compose permissions
```commandline
sudo chmod +x /usr/local/bin/docker-compose
```
6. Disconnect from the server
```commandline
~.
```
7. Copy `copmose.prod.yaml` to the server
```commandline
scp -i <path to a .pem file> .\compose.prod.yaml ec2-user@<IP of the instance>:
```
8. Copy `.env` to the server
```commandline
scp -i <path to a .pem file> .\.env ec2-user@<IP of the instance>:
```
9. Connect to the server as in the second point
10. Rename the compose file for a convenience 
```commandline
mv compose.prod.yaml compose.yaml
```
11. Run the compose!
```commandline
docker-compose up
```

# Further steps
- [x] Complete movement to aiogram
- [x] Add proxy for Yandex Music and complete `/add <Link>` command (added /token command)
- [x] Move the bot to buttons