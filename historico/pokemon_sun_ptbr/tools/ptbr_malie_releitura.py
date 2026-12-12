from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
earlier=read(bank_path('story_text',196))['records']
approve(672,{i:earlier[i+3]['target'] for i in [2,3]},'Mesmos versos da primeira leitura em Malie sobre Solgaleo e Lunala.', category='story_text',ids={2,3})
