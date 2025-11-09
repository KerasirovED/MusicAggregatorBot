@echo off

docker rmi kerasiroved/music_aggregator_bot:latest -f
docker build -t kerasiroved/music_aggregator_bot:latest ..\.

pause