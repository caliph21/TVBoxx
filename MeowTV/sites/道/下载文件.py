
s=['http://175.24.197.136:2333/res/2024/1709045265669.vdv',
'http://175.24.197.136:2333/res/2024/1709045518761.vdv']
url='https://cdn.gitmirror.com/gl/duomv/dzhipy/main/drpy_libs/drpy2.min.js'
import  os,requests
for url in s:
	file=os.path.basename(url)
	res=requests.get(url)
	with open(file,'wb') as f:
		f.write(res.content)
		print(f'正在下载{file}')
		f.close()