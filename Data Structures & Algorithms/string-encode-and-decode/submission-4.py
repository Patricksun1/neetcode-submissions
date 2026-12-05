class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            encoder = f"{len(s)}:"
            message = encoder + s
            res += message

        return res


    def decode(self, s: str) -> List[str]:
        strs = []
        buffer = s
        while len(buffer) > 0:
            index = buffer.find(":")
            length = int(buffer[:index])
            body = buffer[index + 1:]

            msg = body[:length]
            strs.append(msg)
            buffer = body[length:]
        
        return strs
