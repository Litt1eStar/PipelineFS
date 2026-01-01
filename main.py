import os
import yaml
from pathlib import Path

def createPath(path):
	if not path.exists():
		path.mkdir(parents = True, exist_ok = True)

def loadYaml(fileName):
	if not Path(fileName).exists():
		raise FileNotFoundError(f"Config file not found : {fileName}")

	with open(fileName, 'r') as f:
		config = yaml.safe_load(f)

	if config is None:
		raise ValueError("Config File is Empty")

	if not isinstance(config, dict):
		raise TypeError("Root of YAML must be a dictionary")

	return config

def buildStructure(base_path, structures):
	for name, content in structures.items():
		path = base_path / name
		createPath(path)
		
		if isinstance(content, dict):
			buildStructure(path, content)

		if isinstance(content, list):
			for item in content:
				(path / item).touch()

if __name__ == "__main__":
	pipelineConfig = loadYaml("pipeline.yaml")
	structures = pipelineConfig["structure"]

	destinationPath = Path.home() / "OneDrive/Desktop/PipelineTest"

	buildStructure(destinationPath, structures)
