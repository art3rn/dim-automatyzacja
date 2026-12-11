#!/usr/bin/env python3
"""Tworzy lokalne konfiguracje IntelliJ (pomijane przez Git)."""
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
params={2:'Ala Nowak',3:'3 -1 10',4:'2 3',5:'0 5 21',6:'both example.txt "Nowa linia"',7:'both nowy-katalog',8:'sort dane.txt',9:'1 2 3 10',13:'basic 300',15:'1.2.0 zmiany-wersji-1.2.txt'}

def xml(path,element):
    path.parent.mkdir(parents=True,exist_ok=True)
    ET.indent(element); ET.ElementTree(element).write(path,encoding='unicode')

folders=sorted((ROOT/'zadania').glob('[0-9][0-9]-*'))
folders=[p for p in folders if (p/'Main.groovy').exists()]
for project in [ROOT,*folders]:
    base=ET.Element('project',version='4')
    comp=ET.SubElement(base,'component',name='ProjectModuleManager')
    mods=ET.SubElement(comp,'modules')
    selected=folders if project==ROOT else [project]
    for folder in selected:
        name='Automatyzacja'+folder.name[:2]
        rel=folder.relative_to(project) if project==ROOT else Path('.')
        p=str(rel/name)+'.iml'
        ET.SubElement(mods,'module',fileurl='file://$PROJECT_DIR$/'+p,filepath='$PROJECT_DIR$/'+p)
    xml(project/'.idea/modules.xml',base)
    misc=ET.Element('project',version='4')
    manager=ET.SubElement(misc,'component',name='ProjectRootManager',version='2',languageLevel='JDK_11',**{'project-jdk-name':'25','project-jdk-type':'JavaSDK'})
    ET.SubElement(manager,'output',url='file://$PROJECT_DIR$/out')
    xml(project/'.idea/misc.xml',misc)
    (project/'.idea/.name').write_text('Automatyzacja' if project==ROOT else 'Automatyzacja'+project.name[:2])
    for folder in selected:
        nr=int(folder.name[:2]); name='Automatyzacja'+folder.name[:2]
        path='$PROJECT_DIR$/'+str(folder.relative_to(ROOT)) if project==ROOT else '$PROJECT_DIR$'
        run=ET.Element('component',name='ProjectRunConfigurationManager')
        cfg=ET.SubElement(run,'configuration',default='false',name=f'Zadanie {nr}',type='GroovyScriptRunConfiguration',factoryName='Groovy')
        ET.SubElement(cfg,'module',name=name)
        for key,value in [('path','file://'+path+'/Main.groovy'),('workDir','file://'+path),('params',params.get(nr,'')),('vmparams',''),('debug','false'),('addClasspath','true')]:
            ET.SubElement(cfg,'setting',name=key,value=value)
        ET.SubElement(cfg,'method',v='2')
        xml(project/'.idea/runConfigurations'/f'Zadanie_{nr}.xml',run)
for folder in folders:
    name='Automatyzacja'+folder.name[:2]
    mod=ET.Element('module',type='JAVA_MODULE',version='4')
    comp=ET.SubElement(mod,'component',name='NewModuleRootManager',**{'inherit-compiler-output':'true'})
    ET.SubElement(comp,'exclude-output')
    content=ET.SubElement(comp,'content',url='file://$MODULE_DIR$')
    ET.SubElement(content,'sourceFolder',url='file://$MODULE_DIR$',isTestSource='false')
    ET.SubElement(content,'excludeFolder',url='file://$MODULE_DIR$/out')
    ET.SubElement(comp,'orderEntry',type='inheritedJdk')
    ET.SubElement(comp,'orderEntry',type='sourceFolder',forTests='false')
    entry=ET.SubElement(comp,'orderEntry',type='module-library')
    library=ET.SubElement(entry,'library',name='Groovy 5.0.3',type='Groovy')
    roots=ET.SubElement(library,'CLASSES')
    ET.SubElement(roots,'root',url='file://$MODULE_DIR$/../../.runtime/groovy-5.0.3/lib')
    ET.SubElement(library,'JAVADOC'); ET.SubElement(library,'SOURCES')
    ET.SubElement(library,'jarDirectory',url='file://$MODULE_DIR$/../../.runtime/groovy-5.0.3/lib',recursive='false')
    xml(folder/(name+'.iml'),mod)
print('Utworzono konfiguracje IntelliJ dla',len(folders),'projektów Groovy oraz projektu zbiorczego.')
