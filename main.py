import os
from pathlib import Path

def createPath(path):
	if not path.exists():
		path.mkdir(parents = True, exist_ok = True)

if __name__ == "__main__":
	destinationPath = Path.home() / "OneDrive/Desktop/PipelineTest"
	assetSrc = "assets"
	configSrc = "config"

	#Create Destination Folder if not existed
	if not destinationPath.exists() :
		destinationPath.mkdir(parents = True, exist_ok = True)

	assetPath = destinationPath / assetSrc
	configPath = destinationPath / configSrc
	
	createPath(assetPath)
	createPath(configPath)

