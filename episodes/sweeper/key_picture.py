# key_picture.py out::seeds::steps::cfg::prompt ... : a clean anime key picture (Animagine XL 4.0, OpenRAIL++), on the processor
import sys, torch, time; from diffusers import StableDiffusionXLPipeline as P, EulerAncestralDiscreteScheduler as Eu; from PIL import Image
D=__import__('os').environ['ANIMAGINE']   # folder with cagliostrolab/animagine-xl-4.0, 7 GB, not in git
torch.set_num_threads(4)
p=P.from_pretrained(D,torch_dtype=torch.bfloat16); p.scheduler=Eu.from_config(p.scheduler.config); p.vae.to(torch.float32); p.vae.enable_tiling(); p.set_progress_bar_config(disable=True)
NEG='painterly, sketch, blurry, 1girl, multiple boys, lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, cropped, worst quality, low quality, low score, bad score, jpeg artifacts, signature, watermark, photo, realistic, 3d, child, chibi'
for j in sys.argv[1:]:
    out,seeds,n,g,pr=j.split('::')
    for s in seeds.split(','):
        t=time.time()
        with torch.no_grad(): l=p(pr+', masterpiece, high score, great score, absurdres',negative_prompt=NEG,width=1344,height=768,num_inference_steps=int(n),guidance_scale=float(g),generator=torch.Generator().manual_seed(int(s)),output_type='latent').images; y=p.vae.decode(l.float()/p.vae.config.scaling_factor).sample[0].clamp(-1,1)
        Image.fromarray(((y.permute(1,2,0)+1)*127.5).round().byte().numpy()).save(f'{out}_{s}.png'); print(out,s,round(time.time()-t),'s',flush=True)
