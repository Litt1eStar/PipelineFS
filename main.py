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
	folders = pipelineConfig['folders'].keys()

	destinationPath = Path.home() / "OneDrive/Desktop/PipelineTest"

	if not folders:
		print("Error in pipeline.yaml : Folder Structure is not Exist")

	for src in folders:
		path = destinationPath / src	
		createPath(path)
