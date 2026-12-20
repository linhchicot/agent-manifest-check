from manifest_check import check
good={"version":1,"site":{"name":"x","description":"d"},"networks":[{"name":"n","front_man":"f","hocon":"n.json","description":"d"}]}
assert check(good)[0]==100, check(good)
assert check({})[0] < 50
assert check([])[0]==0
print("tests pass")
