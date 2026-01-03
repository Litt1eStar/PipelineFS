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

def validationStructure(structures):
	if not isinstance(structures, dict):
		raise TypeError("Structure Must be Dictionary Type")
	
	for folderName, content in structures.items():
		if not isinstance(folderName, str):
			raise TypeError("Folder Name must be string")
		elif isinstance(content, dict):
			validationStructure(content)
		elif isinstance(content, list):
			for item in content:
				if not isinstance(item, str):
					raise TypeError("File Name must string")

		else:
			raise TypeError("content must be dict ot list")


def validationPipeline(config):
	if "structure" not in config:
		raise KeyError("pipeline.yaml missing required key : structure")
	
	if not isinstance(config["structure"], dict):
		raise TypeError("structures in pipeline.yaml must be dictionary")

def runPipeline(configPath, destinationPath):
	pipelineConfig = loadYaml(configPath)
	validationPipeline(pipelineConfig)
	validationStructure(pipelineConfig["structure"])
	buildStructure(destinationPath, pipelineConfig["structure"])


if __name__ == "__main__":
	try:
		runPipeline("pipeline.yaml", Path.home() / "OneDrive/Desktop/PipelineTest")
	except Exception as e:
		print(str(e))
