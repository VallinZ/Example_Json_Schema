class encoding:
    def __init__(self):
        self._channels = {}
    
    def channel(self, channelName: str):
        if channelName not in ["x", "y", "color"]:
            raise ValueError(f"Invalid channel: {channelName}")
        self._currentChannel = channelName
        return self
    
    def field(self, fieldName: str):
        if not hasattr(self, "_currentChannel"):
            raise RuntimeError("channel() must be call before field()")
        self._channels[self._currentChannel] = {"field": fieldName}
        del self._currentChannel
        return self
    
    def toDict(self):
        return self._channels
    
class visualization:
    def __init__(self):
        self._spec = {"type": "visualization"}

    def mark(self, markType: str):
        if markType not in ["bar", "line", "point", "area"]:
            raise ValueError("Invalid mark type: {markType}")
        self._spec["mark"] = markType
        return self
    
    def addEncoding(self, encoding: encoding):
        self._spec["encoding"] = encoding.toDict()
        return self
    
    def toDict(self):
        return self._spec
    
class layout:
    def __init__(self):
        self._spec = {"type": "layout", "children": []}

    def direction(self, direction: str):
        if direction not in ("vertical", "horizontal"):
            raise ValueError("Invalid direction: {direction}")
        self._spec["direction"] = direction
        return self
    
    def gap(self, gap: str):
        self._spec["gap"] = gap
        return self
    
    def addChild(self, child):
        self._spec["children"].append(child.toDict())
        return self
    
    def toDict(self):
        return self._spec