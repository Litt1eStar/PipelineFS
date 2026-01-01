import os
import yaml
from pathlib import Path

def createPath(path):
	if not path.exists():
		path.mkdir(parents = True, exist_ok = True)

def loadYaml(fileName):
	config = None
	with open(fileName, 'r') as f:
		config = yaml.safe_load(f)
	return config

if __name__ == "__main__":
	pipelineConfig = loadYaml("pipeline.yaml")

	destinationPath = Path.home() / "OneDrive/Desktop/PipelineTest"
	assetSrc = "assets"
	configSrc = "config"

	#Create Destination Folder if not existed
	if not destinationPath.exists() :
		destinationPath.mkdir(parents = True)

	assetPath = destinationPath / assetSrc
	configPath = destinationPath / configSrc
	
	createPath(assetPath)
	createPath(configPath)

