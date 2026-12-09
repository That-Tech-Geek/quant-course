"""Animated Manim slides synchronised to locally synthesised narration."""
from __future__ import annotations
import json, os
from pathlib import Path
from manim import *

config.pixel_width=854
config.pixel_height=480
config.frame_rate=15
config.background_color="#101722"
BG="#101722"; WHITE="#EAF0F6"; MUTED="#AAB7C4"; TEAL="#55D6BE"; GOLD="#F2C879"; CORAL="#FF7A83"; BLUE="#78A9FF"

def label(text,size=20,color=WHITE):
    return Text(text,font="DejaVu Sans",font_size=size,color=color)

def diagram(kind):
    if kind in ("distribution","diagnostics","wasserstein"):
        axes=Axes(x_range=[-3,3,1],y_range=[0,0.55,.1],x_length=4.7,y_length=2.1,tips=False,axis_config={"color":MUTED})
        a=axes.plot(lambda x: .399*__import__("math").exp(-x*x/2),x_range=[-3,3],color=TEAL)
        b=axes.plot(lambda x: .36/(1+.65*x*x),x_range=[-3,3],color=GOLD)
        return VGroup(axes,a,b)
    if kind in ("paths","volatility","jumps"):
        axes=Axes(x_range=[0,10,2],y_range=[-2,3,1],x_length=4.7,y_length=2.3,tips=False,axis_config={"color":MUTED})
        import numpy as np
        rng=np.random.default_rng(19); group=VGroup(axes)
        for i,c in enumerate([TEAL,GOLD,BLUE]):
            y=np.cumsum(rng.normal(0,.35+i*.06,65)); y=np.clip(y,-1.9,2.7)
            points=[axes.c2p(float(x),float(v)) for x,v in zip(np.linspace(0,10,len(y)),y)]
            curve=VMobject().set_points_as_corners(points).set_stroke(c,width=2.4); group.add(curve)
        if kind=="jumps":
            group.add(label("Discontinuous repricing",15,CORAL).next_to(axes,UP))
        return group
    if kind in ("smile","surface","localvol"):
        axes=Axes(x_range=[-3,3,1],y_range=[0,1,.2],x_length=4.7,y_length=2.2,tips=False,axis_config={"color":MUTED})
        curves=[axes.plot(lambda x:.3+.05*x*x,x_range=[-3,3],color=TEAL),
                axes.plot(lambda x:.34+.035*(x+.8)**2,x_range=[-3,3],color=GOLD)]
        return VGroup(axes,*curves)
    if kind in ("replication","impact"):
        x=Line(LEFT*2.1,RIGHT*2.1,color=MUTED)
        y=Line(DOWN*1.2,UP*1.2,color=MUTED)
        pts=VGroup(*[Dot([xv,yv,0],color=TEAL) for xv,yv in [(-1.5,-.7),(-.9,-.35),(-.2,.05),(.6,.3),(1.3,.8)]])
        return VGroup(x,y,pts,Line([-1.7,-.85,0],[1.6,.9,0],color=GOLD,stroke_width=3))
    if kind in ("fourier",):
        c=Circle(radius=1.05,color=TEAL); dots=VGroup(*[Dot(c.point_at_angle(a),color=GOLD) for a in np.linspace(0,TAU,9)[:-1]])
        return VGroup(c,dots,Line(LEFT*1.4,RIGHT*1.4,color=MUTED),Line(DOWN*1.4,UP*1.4,color=MUTED))
    if kind=="hawkes":
        axes=Axes(x_range=[0,10,2],y_range=[0,2.5,.5],x_length=4.7,y_length=2.2,tips=False,axis_config={"color":MUTED})
        curve=axes.plot(lambda x:.25+1.45*__import__("math").exp(-.8*max(0,x-3)) if x>=3 else .25,x_range=[0,10],color=TEAL)
        events=VGroup(*[Line(axes.c2p(t,0),axes.c2p(t,.25),color=GOLD,stroke_width=3) for t in [1,2,3,3.3,4,5.8,7,8]])
        return VGroup(axes,curve,events)
    if kind=="hunterguard":
        a=RoundedRectangle(width=1.8,height=.9,color=TEAL).move_to(LEFT*1.4+UP*.4)
        b=RoundedRectangle(width=1.8,height=.9,color=CORAL).move_to(RIGHT*1.4+UP*.4)
        g=RoundedRectangle(width=2.4,height=.75,color=GOLD).move_to(DOWN*1)
        return VGroup(a,b,g,label("HUNTER\nENTRY",15).move_to(a),label("GUARD\nEXIT",15).move_to(b),label("RISK GATE",14).move_to(g),
                      Arrow(a.get_bottom(),g.get_top()+LEFT*.45),Arrow(b.get_bottom(),g.get_top()+RIGHT*.45))
    if kind=="calibration":
        axes=Axes(x_range=[0,5,1],y_range=[0,1,.2],x_length=4.7,y_length=2.2,tips=False,axis_config={"color":MUTED})
        return VGroup(axes,axes.plot(lambda x:.15+.7*__import__("math").exp(-((x-2.4)**2)/1.5),x_range=[0,5],color=TEAL))
    return VGroup(Circle(radius=.9,color=TEAL),label("DATA → MODEL → TEST",15,GOLD))

class QuantFinanceMasterclass(Scene):
    def construct(self):
        path=Path(os.environ.get("QF_MANIFEST","build/manifest.json"))
        beats=json.loads(path.read_text(encoding="utf-8"))["beats"]
        old=None
        for i,b in enumerate(beats,1):
            if old is not None: self.play(FadeOut(old),run_time=.18)
            top=label(f'QUANT FINANCE MASTERCLASS     CHAPTER {b["chapter"]:02d}',13,TEAL).to_edge(UP,buff=.22)
            title=label(b["title"],25).scale_to_fit_width(12.0).next_to(top,DOWN,buff=.18)
            formula=label(b["formula"],22,GOLD).move_to(LEFT*3.0+UP*.35).scale_to_fit_width(5.7)
            visual=diagram(b["visual"]).scale(.82).move_to(RIGHT*3.45)
            footer=label(f'FIRST PRINCIPLES  •  IMPLEMENTATION  •  VALIDATION     {i:02d}/{len(beats):02d}',10,MUTED).to_edge(DOWN,buff=.12)
            slide=VGroup(top,title,formula,visual,footer)
            self.add_sound(b["audio_path"],gain=1.0)
            self.play(FadeIn(slide,shift=UP*.06),run_time=.45)
            self.wait(max(.15,float(b["duration"])-.45))
            old=slide
        if old:
            self.play(FadeOut(old),run_time=.25)
            end=VGroup(label("DERIVE IT. IMPLEMENT IT. TEST IT.",30,TEAL),
                       label("Reproducible evidence beats elegant claims.",18)).arrange(DOWN,buff=.3)
            self.play(FadeIn(end),run_time=.6); self.wait(2)
