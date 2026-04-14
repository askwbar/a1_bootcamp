import sys
s = int(sys.argv[1])

if s == 0:
    sys.exit("error: s must be +")
for i in range(1, s+1):
    print(i)

print('domne')
sys.stderr.write("eror\n")
sys.stdout.write("done\n")
print(sys.version)
print(sys.platform)
sys.setrecursionlimit(2000)
sys.stdout.write("enter a number\n")
s = int(sys.stdin.readline().strip)
sys.stdout.write(f"you entered: {s}\n")
