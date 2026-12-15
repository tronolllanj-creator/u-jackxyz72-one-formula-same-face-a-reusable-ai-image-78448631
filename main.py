# make.fun entry
import os
output_dir='/output'
os.makedirs(output_dir,exist_ok=True)
TEXT='''FACE: Kai; round face, wide-set almond eyes, flat brow, small nose, thin mouth, pale skin, high hairline, left jaw scar.
STYLE+LIGHT: digital matte, muted teal-grey palette, key front-left, rim back-right, mid contrast, cool tone.
TEMPLATE: paste FACE and STYLE+LIGHT verbatim; slots [POSE=stand][WARD=denim][CAM=wide][SCENE=street].
Scene 1: Kai round face wide almond eyes flat brow small nose thin mouth pale skin high hairline jaw scar; cool teal matte key FR rim BR; [POSE=stand][WARD=denim][CAM=wide][SCENE=street].
Scene 2: Kai round face wide almond eyes flat brow small nose thin mouth pale skin high hairline jaw scar; cool teal matte key FR rim BR; [POSE=walk][WARD=coat][CAM=otl][SCENE=park].
Scene 3: Kai round face wide almond eyes flat brow small nose thin mouth pale skin high hairline jaw scar; cool teal matte key FR rim BR; [POSE=sit][WARD=hoodie][CAM=close][SCENE=room].
CHECK: eyes match, hands 5 fingers, likeness held, key still left, palette no creep, texture clean.'''
file_path = os.path.join(output_dir, ".".join(["entry", "txt"]))
open(file_path,'w',encoding='utf-8').write(TEXT+'\n')
