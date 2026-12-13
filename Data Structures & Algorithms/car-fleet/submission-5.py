class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # make a sorted list
        position_speed = sorted(list(zip(position,speed)), reverse=True)
        # iterate from closest to furthest
        fleets = 0
        #print(position_speed)
        ahead_tta = -1

        for position, speed in position_speed:
            #print("ahead tta", ahead_tta)
            time_to_arrive = (target - position) / speed
            #print(time_to_arrive)
            if time_to_arrive > ahead_tta:
                # make new
                fleets +=1
                ahead_tta = time_to_arrive
            
        
        return fleets
