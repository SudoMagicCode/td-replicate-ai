import json
from typing import Dict, Any


class menuSource:
    def __init__(self, names: list[str], labels: list[str]):
        self.menuNames = names
        self.menuLabels = labels


class ReplicateAI:

    def __init__(self, ownerOp: OP):
        self.ownerOp = ownerOp
        self.replicate: webclientDAT = ownerOp.op('webclient_replicate')
        self.img_buffer: moviefileinTOP = ownerOp.op('moviefilein_buffer')
        self.prompt: textDAT = ownerOp.op('in_prompt')

        self.GenerationTime: TDU.Dependency = tdu.Dependency(0)
        self.Generating: TDU.Dependency = tdu.Dependency(False)
        self.SafetyFilterList = menuSource(
            names=["block_low_and_above",
                   "block_medium_and_above",
                   "block_only_high"],
            labels=["Strict",
                    "Average",
                    "Permissive"])
        self.Aspects = menuSource(
            names=["1:1", "9:16", "16:9", "3:4", "4:3"],
            labels=["1x1", "9x16", "16x9", "3x4", "4x3"])

    def Generate_image(self) -> None:
        '''Image generation function

        Constructs headers and payload appropriate for requesting an image from replicate.com
        '''
        print("generating image")
        url = parent.replicate.par.Replicateurl.eval()

        headers: dict = {
            "Authorization": f"Bearer {parent.replicate.par.Apikey.eval()}",
            "Content-Type": "application/json",
            "Prefer": "wait"
        }

        payload: dict = {
            "input": {
                "prompt": self.prompt.text,
                "aspect_ratio": parent.replicate.par.Aspect.eval(),
                "output_format": "jpg",
                "safety_filter_level": parent.replicate.par.Safetyfilter.eval(),
            }
        }

        self.Generating.val = True
        self.replicate .request(
            url, 'POST', header=headers, data=json.dumps(payload))

    def Handle_response(self, dat: webclientDAT, statusCode: Dict[str, Any],
                        headerDict: Dict[str, str], data: bytes,
                        id: int) -> None:
        '''Handles responses from image generation client
        '''
        print(statusCode)

        match statusCode.get('code'):
            case 201:
                response = json.loads(data.decode('utf-8'))
                img = response.get('output')
                metrics = response.get('metrics').get('total_time')
                self.GenerationTime.val = metrics
                self.img_buffer.par.file = img
                self.Generating.val = False

            case _:
                print("something went wrong with our request")
