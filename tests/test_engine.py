import unittest
from engine import puzzle, shortest_path, valid_move

class EngineTests(unittest.TestCase):
    def test_example(self):
        for a,b in zip(['cold','cord','card','ward'],['cord','card','ward','warm']):
            self.assertTrue(valid_move(a,b))
    def test_invalid(self):
        self.assertFalse(valid_move('cold','warm'))
        self.assertFalse(valid_move('cold','colx'))
        self.assertFalse(valid_move('cold','cold'))
    def test_generation(self):
        for i in range(1,32):
            seed=f'2026-12-{i:02}'
            p=puzzle(seed,'daily'); self.assertEqual(p,puzzle(seed,'daily'))
            path=shortest_path(p['start'],p['target'])
            self.assertEqual(len(path)-1,p['optimal'])
            self.assertTrue(4<=p['optimal']<=6)
            self.assertTrue(all(valid_move(a,b) for a,b in zip(path,path[1:])))
    def test_no_path(self): self.assertIsNone(shortest_path('xxxx','cold'))
