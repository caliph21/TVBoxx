url='https://cdn.gitmirror.com/gl/duomv/dzhipy/main/drpy_libs/drpy2.min.js'
import  os,requests
file=os.path.basename(url)
res=requests.get(url)
with open(file,'wb') as f:
	f.write(res.content)
	f.close()