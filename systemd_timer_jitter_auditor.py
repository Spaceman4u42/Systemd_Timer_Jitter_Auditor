def main():
 import os,json
 print(json.dumps(dict(tool='Systemd_Timer_Jitter_Auditor',load=os.getloadavg())))
if __name__=="__main__": main()
