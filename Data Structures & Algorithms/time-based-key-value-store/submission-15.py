class TimeMap:

    def __init__(self):
        self.hash_map = {}
    
        # key : value = 
        # key: [(timestamp, value)]
        # alice : [(1, happy), (3, sad)]
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hash_map:
            self.hash_map[key] = []
        self.hash_map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        # alice : [(2, happy) , (4, sad) (6, content)]
        # 0 1 2
        # search for 1: returns none
        # search for 2: return happy

        # search for 3: return happy
        # search for 5: return sad

        
        if key not in self.hash_map:
            return ""
        
        values = self.hash_map[key]
        #print(values)
        l = 0
        r = len(values) - 1


        # [1, 3, 7, 9, 11]
        # [(10, value1)]
        last_smallest = ""
        while l <= r:
            mid = (l + r) // 2

            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] < timestamp:
                last_smallest = values[mid][1]
                l = mid + 1
            else:
                r = mid - 1
        # print("values l 0:", values[l][0], "timestamp:", timestamp)
        return last_smallest

        # [10, 20, 30]