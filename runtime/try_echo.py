import socket,subprocess,time,os,sys,random
p=subprocess.Popen([sys.argv[1]])
try:
    for _ in range(50):
        try: s=socket.create_connection(("127.0.0.1",18083),1); break
        except OSError: time.sleep(.05)
    s.sendall(b"hello"); assert s.recv(100)==b"hello"; print("ok short")
    s.close()
    for n in (1,63,64,65,1000,50000):
        d=os.urandom(n); s=socket.create_connection(("127.0.0.1",18083),2); s.settimeout(5)
        s.sendall(d); s.shutdown(socket.SHUT_WR); g=b""
        while True:
            c=s.recv(65536)
            if not c: break
            g+=c
        assert g==d,(n,len(g)); print("ok",n); s.close()
    s=socket.create_connection(("127.0.0.1",18083)); s.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    t=time.perf_counter()
    for _ in range(20000): s.sendall(b"x"*32); s.recv(64)
    print("roundtrip us",(time.perf_counter()-t)/20000*1e6); s.close()
    print("alive",p.poll() is None)
finally: p.kill()
