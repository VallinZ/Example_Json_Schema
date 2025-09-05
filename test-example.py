import unittest
import json
from builder import encoding, layout, visualization

def load_spec(filename):
    with open(filename, "r") as f:
        return json.load(f)

class TestSpecBuilders(unittest.TestCase):
    def test_example1(self):
        spec = layout().direction('vertical').gap("10px").addChild(
                    visualization().mark("point").addEncoding(
                        encoding()
                            .channel("x").field("alpha")
                            .channel("y").field("beta")
                            .channel("color").field("group")
                    )
                )
        expected = load_spec("ex-spec-1.json")
        self.assertEqual(spec.toDict(), expected)

    def test_example2(self):
        spec = visualization().mark("bar").addEncoding(
                    encoding()
                        .channel("x").field("x-axis")
                        .channel("y").field("y-axis")
                        .channel("color").field("foo")
                )
        expected = load_spec("ex-spec-2.json")
        self.assertEqual(spec.toDict(), expected)

if __name__ == "__main__":
    unittest.main()