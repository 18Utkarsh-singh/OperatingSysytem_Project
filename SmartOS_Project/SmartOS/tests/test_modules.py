import unittest
from modules.scheduling import run_scheduling
from modules.memory import allocate_memory
from modules.deadlock import bankers_algorithm
from modules.disk_scheduling import run_disk_scheduling

class TestSmartOS(unittest.TestCase):
    def test_scheduling(self):
        r=run_scheduling([{"Process":"P1","Arrival":0,"Burst":5},{"Process":"P2","Arrival":1,"Burst":3}],2)
        self.assertIn("FCFS",r)
        self.assertGreaterEqual(r["FCFS"]["average_waiting_time"],0)
    def test_invalid_burst(self):
        with self.assertRaises(ValueError):
            run_scheduling([{"Process":"P1","Arrival":0,"Burst":0}])
    def test_memory(self):
        r=allocate_memory([100,500],[212])
        self.assertEqual(r["First Fit"][0]["Allocated block"],2)
    def test_bankers_safe(self):
        r=bankers_algorithm([[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]],
          [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]],[3,3,2])
        self.assertTrue(r["safe"])
    def test_disk(self):
        r=run_disk_scheduling([98,183,37,122,14,124,65,67],53,200)
        self.assertIn("SSTF",r)
    def test_invalid_disk(self):
        with self.assertRaises(ValueError):
            run_disk_scheduling([250],53,200)

if __name__=="__main__": unittest.main()
