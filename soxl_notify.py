# -*- coding: utf-8 -*-
# 既存 soxl_notify.py を全文置換。末尾の END 行までコピー。
# 確認: python soxl_notify.py --check-only / 展開: --show-source
import ast as _ma,base64 as _mb,hashlib as _mh,linecache as _mc,lzma as _mz,sys as _ms
from pathlib import Path as _mp
_MOBILE_BUILD = 'v21-smh-pullback-20270102'
try:
    _mlines = _mp(__file__).read_text(encoding='utf-8').splitlines()
    if '# END '+_MOBILE_BUILD not in [x.strip() for x in _mlines]:
        raise ValueError('末尾まで貼れていません')
    _mtext = ''.join(x.strip()[2:] for x in _mlines if x.strip().startswith('#|'))
    if len(_mtext) != 22145:
        raise ValueError('圧縮部分の文字数が違います')
    _mbytes = _mz.decompress(_mb.b85decode(_mtext))
    if _mh.sha256(_mbytes).hexdigest() != '3f9316137925139fa9d532f06f9190fee2705f29a725792513328d4032a4c514':
        raise ValueError('内容が変わっています')
    _mobile_source = _mbytes.decode('utf-8')
    _mfile = '<'+_MOBILE_BUILD+'>'
except Exception as _merror:
    raise SystemExit('貼り付け内容が不完全か変化しています。末尾のEND行まで貼り直してください。'
                     +' ('+str(_merror)+')') from None
try:
    _mcode = compile(_mobile_source,_mfile,'exec')
except SyntaxError as _merror:
    raise SystemExit('内容照合は成功しましたが、展開コードの構文に問題があります。'
                     +'Python '+_ms.version.split()[0]+' / '+str(_merror)) from None
if __name__ == '__main__':
    if '--show-source' in _ms.argv:
        print(_ma.unparse(_ma.parse(_mobile_source)))
        raise SystemExit(0)
    print('【起動版】'+_MOBILE_BUILD+' / 内容確認OK',flush=True)
    if '--check-only' in _ms.argv:
        raise SystemExit(0)
_mc.cache[_mfile] = (len(_mbytes),None,_mobile_source.splitlines(True),_mfile)
exec(_mcode,globals())
if __name__ == '__main__':
    raise SystemExit(0)
#|{Wp48S^xk9=GL@E0stWa761SMbT8$j;RW7A@m&Bkn@VT6Qap3Y@@2YR=<xD3-!$i)oz0TLXrElF34PU)11eJx9yG1{>JbsWO_oHW9+{kPO6LOOJ!VSBAnrf*
#|R>q!7FY9oID>Z3VDrA$fT+ykY+D{2Y0Z|D>v*&&-IlGb7+P)vEyisRe3|bddW3@{aSOl8u2a6DZ{!3)Qj6Yc@mV0sL9EO=LxZizyC)F`H@ltsX9nB3MbN<;P
#|R?tfofq}122q7W@Jd^+oIR}kUKA5Z?*X*l6xFS1!9Or#=#jsD*rMA+_Gp2U{&~mvrHthE@_6ll(rTBtN&V^{gF;A&W6nff-PXH)lP3hlo?B|~8JxPl}E!Xe@
#|L-DtmEEuTvJu)`*hHum}uO6PN+vY@i$pi$NJckxl0K|4ll({eIoqwFu2HT>yUst=I)Hkw=<Q%uMsXSy*ebcE=W1SnCg%p%BpSVq2yuHx5?%$og(~+pq2Q5ER
#|n>qrX{r(55EpedS8F_me`P{k=Xdm}&@^!K|T3O}aPgwb=U+(~03JmDn)>7qCA&niDP*+DwczPW@?&C(bTjb$D?ZUunGPk1Q`S9?*b<XK4T(gjsLyK_gPv4N+
#|ms|NRKT8!(sl;>8SzGOCnY1gd3%W<eW0WH6fTePT4b8mm@Vqx)>I**LXz*!=a+Y*riin(ZAa*4Ji-G1FT^U#*=JV7nWtt|pC`}qHQ56wE7S{y)+wo`0_h{_V
#|?-X=+X)WtenSBh|Hn#-&0@1c&Dt*Jibof&}V?3FV5rmc&z3+dplgbN9T|5&@ZomN>@l>y?P>eNfemV?gVoib#S#Z^RgdPSU+?I;YW9ywe#y`<sN7p1RC+QpL
#|&Jh2Wv=wIXQ7u4NR0Q{=M55rocu*1%^DfSj<mT8;=i4GOrGDGdo6d&j7)RC8Hf&oudlAisc6w1p=?^WN4?pC<4d5N4X_yUW{aK5C7G;V$*%Kc3oWMmRrTMr-
#|0Bmo!)mHR7LLHRAqIOe;*{ZgTMw3AJ0dw%gzI#!#l-?_<4D_}#wEU0bgQee^3#V}))`Vt1nnY%Cp@@Y5n40%25ed??36J4;yM7LlieZekQ$JsnuQKmeJTp~*
#|%taL-In!j}sc!C!cE-iV%B4DDnVaQA{~NOXmX04(`qZvmPgMSiR=px#q$U5msHE|3K_HM;g7zK~#q!RIEf^jLxhbbBaCzV@rFE%bE!4@x+PR9cBT(?|W?B;v
#|V5HKQcM<2K6Zhmkf`|vNh60gHmP}uglD<EigZ<UNd>=GUy<;m;AJhhrc0Xfh5=M7MGWP1v5m&F#>HEK4PG<0e@Qig~+o|oti95nyl~9r?@c*IbV0gCJY~`Z%
#|LrTiaN@!B1xGu5#@f@&ymjQ6n?shXBW(EAyd$EA8g*9x|3riEXl*BVh3PU{ccciioLN~+Of8}NCRP&51CHD<*Z}+8MP`>2H0pR_!jc7vOodxe-&KtZ0zEU}@
#|N}|6LoHNAPh&ue>|E1mO>oWDm7g|l1x?n*qM<iX-z9eGfl3};z@BE~kZ8*vi862bgT;`*mJNtE;N>OA~(_x6I(1rDHAIKgGOmPBR`g0~OxM(pWQ6Ft_hui8;
#||3M6t=!SKqZ0i(+*i9~!Gf6kY%eJ4rohrpP{UT$OmpIZF#y~u`KH)F_(v-F#dH18S#oarB)B(h(*HkwI?Dk<Xuv*OFb+9Fb|95yEoXq&2<xT-S6ltQqAKJnK
#|6;6r!6ATCMqZvXN8&Xz?RsI_TlH8oOsez0wWh+qaq0d8-#z6AGg0a1BDHWS9bfMVfGkHq3DvV;6mB}^G_w23lV@Rl^RGeRwZdZ||K((SB@lbu{b;S@TDH%01
#|mgsDTm^>>&<tUbT^bO#doqG~zWv1@}yC#Xy0V8Q3M1TlW@kBOHK=B+%`{A^sWKU)cf?CETp-iFk$cCT56H7TCtD;DIs~%_U;sN?T(>)Kap?yc*L&kuRdm);n
#|RhBA<O6)chx{yt_08WXk=S&dWtPE(rSC6v(UT#FKYVf#$zby!c3>sR2EXjCUJJ1~QKLUjypdslatSO3)o|hVxD7dXdY$JQ0eeNR9KhJ(BRGuG1`Th9od<L90
#|Atl@<d01YD@IO(P08lZU&4JF@bG^t{GSYaRCZY9GK|k<4_#3z&VTP*v{Eh5kH${`RR6G`oYpgy%)G94y^2{kn;QdZY)cMSk#vTu1QZ3n2&O9r>3K**Y^MqqK
#|Ja^h=o`?=uf&m+*%(DgU0hpy^n$n(W+B7uXiEa?z(&f!^eB$wtV*~nfmo|+MPfopx=5pGt<xw%BZb>*){dZ(4bOMrG=bC`st|U+s-8=Y5v^rYshnRHb8&+97
#|qz(IMD27zhv$v~C83SKKDUz})dUE~+92md5L{2Z;fIwd>yfz)d%_>j@bhI9<WT@7(naMcu_8#HQEb}t2_e7%g8g3D?;Sy)^cjeR%8X|>w_3Y|}X0MWh*d%B1
#|9h-oCP%sH&=S1_l7v8932P!F(maHLr%Zsh@GaS=l`Ol;__yb&Xvj4o!m_vPhgk~{{f*|G~h3mUa(uTkRG$}@>-NQyM2bKWztF+Aynh5ENRO6U21_>QMPdZ;a
#|W|KKM*!To2eLQ{t&Gf#fMB?bloUZd;C<uALBJ={J{tv6M^ZCcHVru$1XPX1I8)SIvIDUR-{)23|RNY6={C=?S_+(1SZ(XkP@3#il@@QqI0HF{{%sdTcW@1eq
#|=wq&0v?owNFG}&!jhLgAcyA0LGv>4&(Z8xLQSg+F(uxG=9TwN>?;UIS{eU#zsS6Z$r%X@ez2pYQ#vca~Iy;37WOev$NUTTPfx7?N5YVL?7#T1X9ZaD-L<8{i
#|p>7_>R(Ym`%+l7T%*31?zWjV-eA>?k@r9_?4Eg%5@CiZ^7wcQ#W3P$(b2>5d>9Hq_((y4~0ny>VZ|R14J?d}2$au|qZNuLvqT8vNi$ig?+a+;u^89^M{M`&3
#|R|Ico2*zYDyKF*kkNdb=DL@^<Tc>TgP3r?67MO~`lP1$)pc({~w+6-$Acrd2#cfrfh>2Qzn72P^MGe4@k$pYpx<TE51%lOg=YOfqpa@nFfP8!P*ct*=cPhl0
#|2o2NRt%#HrkFN2b^7%j1E^Q_TVy5EC>)u8%JISN3@&ADIDsup=b;%~+NEq&{KhDDUEcb3hfQ{JFK%u&XB1Sl@s*WC)(6#2v+N*aQ8*P?{BAXPKO4|SwOJTAd
#|8La@|n&Mp3eGIvmK&8~DK3=>oV({cfTe_EzRRnBfg6BFaZ(TT`?s;ff{Q=}`HQ*}P!)~QIQx#&RO0L-LL0<iyi0`=ig7C>w2*>l8QIBJq7vB3Vd-<*qW0jmb
#|5FquM@y4Zc?0;7$$jI(?_B?$I2sk6yA4~`s_6CTzrx}&EoTG1S-}z<FobI~j{B+o5YZ7}mYKbP}ZHstTL1nG8-K5-|1WF3CH|!@cn77V|9AxNq_fv_pOX!zm
#|F7&L{^THVMpt#4m%j-+HhnGwJMrg5XM!PCSMyrQ?G<#7Thg$%fn(!Xy)(JkXowf~D5TZPCu(31eL0j^tH*Pka<MH^b)j?~UWA&QU@^Ho9jq+c}mRZ=`#>f*#
#|q3Xh?69MNo)G)T3fWhzXa!7phKH{v(q9*aDE0N9BaH3E-3`cmWw3Dj;mc}#0DYVb|>$Z?-WzDR_1hS6VN#u)+h>4w>`{1aaD&w54x(ZNzBMHS}b+0o5)(E}w
#|C4G?SGZpz3s7D);EHLnZ)xbOqOdgT}Pyo@>Nv+6$+7%GON2HFEsV3328Z-zxyH}@Zi9oNTkLM$PiS+lXDW7uk^e%7HL1CH~ZVMFaVZ;`ezj`QP_NwUu2zXch
#|8E4pN3U0>i!`M}UZEkBl`Q$3s_X+Y8T~u(o+@I>4rl|5X18W8$`~t8N=K6cPPl4T|1yQf8$Y7%ntIb(Dck&T(u&N$vvHW8pMG+f&^#|3G2u%*n^3AyzZ+Ur+
#|mIi=1+^TuT5xI;cvDL$0WeM79F4qbiMtVj^EN6bj1OtNI{hQQF9}=5-OV>iI`Yf5>TmJTv@W7ULWq`dh5{>frapU_jF-)&$OS<r~^Q{zG4BZ{6{iTv2u|2#W
#|ib7c#`V%@}kdv+R#qqrP48AMCMaBAx(Jc{Hypme6M_(tmN3aR;NQy=RfOp-ojS+b?@HMjcd(=B_HTkjU!YywE6Ik6yf}2YMb`52URT>7xeISw=zr6^wtl($#
#|JKLN7OAxbb31{ZaE%N5(+G2-DM+;EAL*ZKCL<F3HjK^lB*H#?6vpuQbnY2eSpyM$o%vfZL2W$QpkT_S_PBV;joyhrOoYFR!=-tKItES2COp0Z{f!b(X7%uKC
#|K0+HkxEf>ek9oTnDLLD*r*R$WVCRvP00hgG0p5+}<Ocz!F&4s{iSHc@aHBHbC52yWm{M=pSq2o;_C>8H+lzOHQF^qLz|K}5OM9_M5XWqn_v#KED?>q*yxFL!
#|ABElz?KQ{QX^=GwzbFjqd!>SoSDno?<;7A)O!CNHsr5m_nj<cw&sDg_USK%dD#rH*qBcaDux$50L;T$cm<n%^M{W>P_hspuV-BK~QQ?sKjFSHZW4D^1&SAtE
#|t;ky0uRTzNxf#66x%Entrpkw0lzH7hl<odg9gI>P7Ipi<IL<ZquviU>_u8SIo(t?}?_gSpn@fRYwr{&z*RF!?WU1yI`gSgQq}AYiXFRf|@rL?g2!~kAht2#E
#|q(t)oWpt_0)4*dgw9-Sfnh>&4O~o<}rrsQRj)?oEo#~3wk`vZz043QJ#&g@b0MMw{V4L^)3y_C3SGtzK+0ukh{oi{l9V4j%>7%!@yn`r9=G;>&a*YF5>auy#
#|?n>b1zmA6^SylRstZry_No^jL;8#eJX2axrr3p?+jC?{A@YS;E59Mvs{*5En$?yahjf<$2HHx$X;+atEM<=!psVu!a?pz+WdTisW7mk+YFEaaDV$+fD(ykXO
#|YNzL>(M2pEGnm;&{$>7ygo0)qbVpnHGE{V4)+_Fag1pAEWj<~TyZ}M|xox`QduFNN(g-K!X(Rb>i1~~G7-F&JmoGFPuyH>2`YAU*YNGgN9>OEz1bOkOA-y;n
#||1#j84ti>-3q0FUvSx*J|K6cP?RN5i3<_yh{zy_<M?d<M(LWh-aNaac?iH^0cP?ozc-QD)hTr2xedPh()?<f6l+E^zlrOASOzI#|S#ujb?^*jjC7^|j;#P4!
#|4YJGSPLEj#ld0dbSBzha`ephGErG3zR|~l6b<CSYZc~;f454C!^OMWL;|ukBb%_S{<1}E?O(4}CJ!56vJ$i^BP@f(xL73bqSZ>z*I@RV#3;c;X2X&~GuVGn+
#|m%IMuT`Mw6C=7N2ErRVmBurIaUB|~suBLKB60-(2zq03K5gYz33{7tSU2QrJat$+F+|}T9DW+WBcSUSBuZlt!Ww*JvUZWdV9;<Y(fPJhMZ~WO;yD7Q$_1-Ee
#|<JXq`*BObNG=2*Ty-55;i4zihZy00zR3U-0HQ?g)8!h{~#%MatIJJjcb4Ri4_L~&=?^CO}5R%n~+8kG^JSGjzU?(^d%>F?+6&4(+BCt3G7C&ywc>`Ye5o~v*
#|f0`pglsYKb_f+I+gA)et?lP|#?4Wt&u22<e#(rD!KRE@^E7VZ+NKow2JXECVO`s*G?iMOX)+gD{Mntt+C{`)767+=0pe+0&JWbaaA-Ijrmz;pw)KJ7i#rA+A
#|B_MgUcNFGN&CoR)Gtq+-UvwfCZT+9vRGS<<9?24wAQFZj2$EaY-&B&{uuOKcKe?n4=AyMX1V5$ml$3Xm0Fb~-6}}Mww6sK+9<nKBVDB8+-ql_iqH6nPjq~SU
#|=qg8<OwZJ$LWW)8Uyb3>W(DN^`J<ZSLYdpk=QXSc(7~T<8borMWRVDMc~ia_MOSh+WzUc+KlHzhbi?Hs(EU+S?5YCKE8t3&%ry*S*Y^4ir>mhK6|@&1bu9^}
#|`pckq(e_|YOkDmj4Q<GmmV1AscE!vQF|Q5<7Dh?q+y&`gV5)J8AW4DCerU744_49usF-Pg-A}&bq3)XUImeDiv+@XTUEMtRl?=L7GfD6UyJ`aAZRoL7v(m8(
#|tj!ka24X4~`G^-Ncq$s1V&N}cU7j1<?)P9P$F0g-$~fV|kSaHS51sW9OwkbaJ%os*bg9-!;1y)xm84jT<hvUtM*w0i(AXX{97;c>B0&dfAPnEH@|I<1h3G9x
#|WSDZDP~M>e6{!C&hsPbcyAQr)<LP(pO7j(JKks=>g%8$%7aztc$031nKV^+AL5e(T>^xoX7e0FlCnXOP$a4OiP~IrxeeBboDfNz3ep)JIPoE)NZrE<Tj-oEu
#|p`2aG)=U)2w`{~`RCJ~;@=xrD*#Tu@?dAG>t5d443_ZB@Qe)wXwf^S8#^@(k?S2|+s;u+Do}nL*l-^*HK6{jv=$Ii+%KGDJgv=E)uWZD4=S#^@yN=XbPw!{a
#|>BCVvIEKwbW^0k_E(4NKquu(t`CafkM*7-e&Hdvz`M#QrTo5V(1HbO(1Tb{8Cds%M(k|&fYSN_fY)g($lFNy-BS-BaFyb+D71T$nGE#}m1vEiPY`&%i3}kb>
#|p)zxH3x0DlDNFiAKGqfG%~2W3ZnBtn0}`Ak76<7ilq}6^f}JGHo%}8|;H+Wb9G1N*9gl4YS(llZM+zf#;x%HS*rsJ82j<x)sb8sRGC~cBnhxpXTn1oHp@yK`
#|?)$uN;qB#@7FJgWk@_}T(1-l-m})~M3;Ei@Hy@uV;+z%9dYG!K>Jk%|btS6QDKpAE;G+>e?Ok~c<rf(N_(_l3?GQ!Put55PT!tASqyToGFipA3DV8V>jmD0w
#|7ElHDCxTkv1<B32uS@4-5=CfR1Ng)BSEXmGpqA5K-@3Q(8^JvL#a;k3E*7MXD6>eO(v&RJF3ZKaUZ8PxIcSS3mMAC*QVE7WPf+k9s3<vv(H>T*dOM92LrLlE
#|4G&|YJcN`0q^97}sO)hfoT{Q5^{wN=s%lMvj(X}In5er3qhb1tqr<}Fll;YDx5+TJW4R1g`&*|7QD!zIlq+dfSy>~C8|8MC<R9)`0nQoj8D!@o#^QScwavBw
#|h7ocV_DIZUFhI}kDKNEJS#&7>3lDba`Bm`eGrAF@0K#Y0xSJwc=oM8T0r|$eBh6@>y&(|0_u%5^cw_%d2VJhvhz7?Yaw_->ov)fdO(-CCnt&dmIdpbovSxw^
#|KIq7Uv>8v;NrhtFv4FR~e~YmsY08BPug}1!Ffa*NJ)G@Fb9u8TL3l5>)`l<i^y9ua3Zl87Vu1)3_^J$ePGNXKyH-J@Y*mOuQ5V>Qp`ypn0*clp&C(bWjTUvB
#|Ud(RVs{0t;K{ccHRv<#!Nu(!k!&YdsE367Da_>(ahDYQ`{2aMSEPchjbrBSAfx9q*o#wXCHW4UaR+u>vNpoBSn?Mj2P^jrag)8F*9aO8N|8oz5NooNICMGd)
#|x&PsuR}nw6uJnIAJYn`~oMc-9)Z9du0Vn>|v4CyAk&5}hj>6P&0GNy7K=YfV-`B+9S&5sYwcYWIc3LUt&+_ZEgwdw1aMq~*vPCB0G~|C~cl3O%Z57eF(oW6c
#|Nip*BcZ;pF%=o!ctvGS7tCp;qEvfQ@#xLHs*@KZr42*&2s%SEpobrsBc=pSxN~+K1eyDg61n73Z%H>;-M4D0WBSxXFl*N-dZcOUk7IMFyi8F)^d=3!zF?=5R
#|5E!h8_23_SL`gLgN-Uhf0nzcF?`4lz&DuSb5rNYrMK5;hHcK3vJNaqHJFRyydoBr;C!ei2xh*pQJ6dI#h4BqHevAPXh?X1Zi{MV%f5o}Jry(#gUPR9Ptp(K5
#|q@abc4RjKOJq%a<{2I*kt(!ABbxQAcLE%ZGaT6lAH0f<9EM_32a`y#asC+Q&dl%k;B51V*w{!h)GbIZlx++3={KqXd7oD)*8#C&glq_ofV+D{z#!1l9a|;f<
#|q1Lh;uMIO8+IFUAwuHgcua7|36*$-p<j44$T)O1~ugzXp6E)5<X)yE8QGq<a!Edm(@3`wdM)_MnC>Z=HW|fRT_0i6V(y}GG!subl?SY>S3XB;1zDs=7%G7L_
#|PRKe_q_DO5BUAppu9})gT!k5MWNn5oN7QZaKPl-DpY9{tFg^^T_Xqm<0$T#Gu%J<xUoo8ReK7AjyH|;qKpL-5k?*t(>523mY#%d!{*EFwz{=6S#ky4Nb}VkY
#|`_PEaefx2d-VhMvcG1?l%mfDiS#=tai>{>@GlH+wFzRCH=`v<XxF5j~I-UX#CZJiB1DhK-Ckni)DJmu4CoV26TsSF;U=@&N!3q<|1isVeXOIMu$@{lg)Pw7a
#|gl9=<OBuJZ@C=!bAbnf}iP5=jx}Q+1poS07W!IKLQsI~VOrItq%fmcm9od&e2e)e`?;ZT@GR`da;@oGD1qo@a{lln`FRrEgQPXEN|NS`-yRhVEc^~J!s`<bp
#|l|xZ9yyI0+c!C6(7GMEWBIuNDV<@Q$0@dcE*1!`PO9sySWR8me!@gfI4hK17t^bLJ1?2R(r35D=rTtanEIz<pRzh!9RuiVZ`@{XrM}vXaga^>;Da*Ln8st{b
#|#RvN|<K}l`FBDwl4y+7=6Omv}L+iE^65$SsFQ`0&6UxCi;`5X2jWVr<tj6)Ykl+QQnB@zEkr6gqv;wl??hef~%j`ZqK1?aB5s{qCpqXWV%^qC6IH&k7_K0nT
#|%mKo~67{7<oh$sG26arD$Fai>em?`Dv#vEo>-+-naLjJ}U0D;lZ*EwMCz|jepf2p?8;GRx7Wl~{4UZkyys%2$12AaA6Q@e7JezxhM$(@KChxkj{Wdh$982-8
#|Q4Cbs6(bEQ4kvA(_fid@$&+ejpX)Ci54DCq>_tAVr2EKMtxo4Od{p>|xFV|+&JUNx&XOM+Y~h4RJW~1-vq;?JnbyB$$`qj4z(VnLoe!JHw7g*j8TD8sTWUbt
#|z;>DQSl|Xcz&(}-nasM6GNs4^HWD+oYWyp$xj0@;%@@)`+SyV<%8~UF$5&Y1rtK~cHEylL?bGn(I3_qZr1~sZwtAYK=zP5H2|3_f-kUfa3|dWV2~kwRF*qG(
#|g1%Jn<a61@2$-^ZJ^@crwhQEFmPyKj(5AN}GQYI0irUxGpoj0|GhUV+y_47+vW5ddUnJG+`q@aGN%W6T(Bs7(z?pAHe-hPO0Lu~s0aaQ0?KP6)$FKd%l&5_t
#|Da&O(LsrM(>TFU?oD223AUmVhfds{8MX^sJgAmcKf16n>z*W5%u!VLZGP~Npb_^L6Bq#xViuJH$0AqzxOkAQb(zF@~Z2qz>JGIGv`dKpSB4gxOH|`644(ih_
#|84%E$+yo!T$Z*C`O~f)=5+Ux_KGpkHRrc2chWWa8(@BmO>or%(fR7)>*c+w_w!ZfdGWirbl$*-8lBx08dnT3oi6kNRfg9;7vC!E8W8iA<!Y|1JX6lL*-leS2
#|m|GM*umtd>%_XG^1agiFz6Lswy4OT;_G&$8t@@)I>^0|F152~>&%JVzoQlZ-$n3)=lI>!u_qH^Iji4j-_j{=;EL?mhf?Bdx9t+b(T$>))v;V{f^Ta%f2}VhB
#|lo9t=^JK!;IFxyE_;z_-{szF*01D5UtzHC^$5|t5@?B}Qm_aGCaZoi(uD_)hAzKfuPEB!JymU(H!FufY>3JlxDuabQn~p3N+Xw-K=|)sk4o!`+a)LS<C78<1
#|a$Dz|ucd6lqO6DOp)6OhTb5}2aEKrv0$k@PY7xZ;rV{3yj+oZ`-aW<W>RD4S?}EmvflGE3BaXzePLBVV@(G8x_qwK%ejRgXlV0Jsn4Q5B2bs?A0@73XhDfKN
#|NetlK`JnB|JNzTvO~OldSkY@63HwrsTx+(MJ^i0n#{Q3drBQ|<Jp%}7FYQ7KtNxU(^1K02>%_NJ!{jWWyDVY5(UAo!VDrRlJ+6++8F*3wh(R%(72Ff<l+dnq
#|rb#Pibz;V0)pNvc&}@WEy750NqK;Tc_;-OZ%@yx=iQ(nhekd$0wQ{V=yr;#2j@5G?(IHU1;5^3#SrA8bmYrn08|2u`P=@U#7)Yr6JQ!22@|RPYY6;5mT-Gs-
#|qwqB&RJ99<krp)wG)O3kNUx{i7J*iF6IChT#&w!FG74d(g?nTtbq(&D5)wqs?5$ATOZs-0YpGA3^04S7!(4tRJdS|%!HZoQLWAR&kv-h<_`nSV=AGA@#C&<C
#|rTEJi>E1yr(@E5@0I-0{L|G{kL4lr3)+c~25xhE5_e(MsSq+@(?98(>d=o!cq*i2}59S$tdr5LcWQ+mG39CFu(W&$e9pA7}(N+wwapiqHk|{x$#^3ar5tPb_
#|`^Aa3nDOm`E)&YkD47)jgl}{3>KY@Mf{qw(QT0l5NeuZ|Z7-)(y>(mmbFr8&H8x^eAQiW3su?Vo+!m^;5g^7;xZFW=;$B!x)I;(H$6qBrov(~;M83<v>{oh-
#|g0+AcOSfYWt}Oi!+!wS9>ZIiw!TN$pC$d2&p8!kvPvp+v<(Z7*C)i>o-Q-a>c_)xSk78c*{s|nu*<kbtvZu&4aXw(LS@Q&+&}VWu*dhDefv00Zqg-|?mGKz0
#|(Mwvb9GK$*VNQpTz5EP0miW2~pRyn8U+$k>BNiEgWPT)Ftm`{?{OoaNg8N@2>MF9N%}vbz^B3L*1)rybh14Aa<8+=nE@u#HV6T$$V5?X$svUHIA9`}bkiZ*j
#|iU|N(>_+V(2rsx=()5f8H;ktPHCh%tyVT@r85MXKo(l#V+V&(#6|oG8{?XewDCFTEe^9zFpn7^z!359j!aGXiWz3lpUL0GBP~Ye*FjrPe0XiJ#k1<l~eS1cM
#|_kKZqPVq1>#>%RA`As{<msZ6ET0UZ=w5cp4oNxHR&Zs`;=oM&q-uOis2%eNsnpF3BC77K8rNI<e;<AQ{u$R+$;rn{kG!;N7?(o4i!OybAsPw6VRmp{`MkPMp
#|v+bnQu_2Y++h>=JXC?=_W?-+RHivZQvY7Wvbuh=3l%;89x;AK-@Qc<Behf9Fbb>Rt@I4Ddxn)DJ3Cm)<!4|?gWA~g#-|BEoj1`@w`b;CHXlvv>ErXN^194hN
#|dxZS9A!YzX&EFs#Yv$CH4{%D608h)%!>e)3?Gpg(n)%*ma?O*|mCuqsp|J^Gu9IWD{t~FzO|h8?z~w2IxgaGPbgf-R>epVlYPQOUvBFiP8J8v}8E>5SpnTjV
#|dh+6oPu_I-r}`x}G+ob~`nHT_l6@SVsd<@uAJkQSik$WeB)B56vtTK~9wYYAH#r~R#IAT}*$w*+zXpMdq0vBbfd07qQ*@a~15xkcf9M`u<A5m5aGqln&o4H`
#|ua8z>gI6u;qQF>sv1u0IN@kT}XBc@udKR9~0~4OTq^o!137fB=zYe?X^>t*Z2XD?KvP8a$1m9L%V1EDSv3Q$2mf)2b&3qEr8Z=g1M6dUC4kiS=l?`#A_0AtT
#|bbj|U5l%s$?M+Y-C@riQpmDp9n>~>e_PNY#8-0T29xGn3OouOVf0Hh|Vq`=>)N8Kwx15aL-xdTf2QW@nAJ4n~as%&BSp~B1*g*JM>#UoBM0hmP=WBi070+B%
#|2FjU&6qD``4rxpAg8%)*=FVglvvJWetT4BUBQMs$XL&ashISdrg%;x2f)CGjCUTouzzgR9c%WK;<Yup&!UxzcJE%5E+OQ6Gm=hwCq`82)T~R#p-*JkeE-_8<
#|02&x_pR)8BbHXHT>rAz@7&q9kY}XYuBYb3~s^H@I1$J2WPOvUch6!AFC(kJJ0$947j)Ur*`5lV>#y9_UYdvwg&lsv{*_|0@rIG<819VcIDv^oQ#D?}KAAgBr
#|L7h2WIb~V!FlyNpl7Rj{IB)U~T`ESJrUaTeG5y8)KXm;CNH2GF43Qp0XZlILQ9DhE;Vo4S4vkCQ2?x$JB3bFIw{;MC-;*_%ZraK#qI4*4y#S=qAnRY^C_12l
#|!R1ixy|+as;-FErOny+aEgeWqx&UYjm>4MuDG`NjM&qTgRBrI+!<-MrX~yPTmkvPte&$nO(i9$E0+%X3EqXW4LK|Cl=OpkAPDlPNAOvo5US#iEBG1=pEuydN
#|F*`MsPU3&*o0fY1W9edi5)GEpRbeowT7xW9uA2L-vrR78L-@k-wn{*H3iuwWcrH0CnFSwJUu`flMGmzlnW}I4&UkbbcIAXV&76|huY<_Q%0M-8$|&5in@=G{
#|b~y+3w{YM9#yx0n<T;bnY4R6q?23RkJRz_0OvBE?_$_;Ry>D-*oj9%1j`-FI=M9*q<|8^%C>I8~ooX-h4OVPcP}-soQEUaVWd)T(J~959clb1cW9oCyc-fIn
#|*i*Y+DpLVn8ki8N%+i^8@9^AECRg4yUui#X#!Mx7MwzoE^KsN8LWks|A+s}EJ(|4E@#oVbmLk3Kbi7i<2s<ls`Nte1Q880(l@T@XdM$|ms^Z8aLkUErbykbB
#|Ux>?nrUiKZ;2(RXMNovd0_r~xIt2$Z)NQH*EInn3)u;U>c<8iysf@_drIJF+>+3M5L^<WSKd5X-IltZCNzDm(?qQJF5)m(<i8b^P>;E`6(sIA{iHizTl(Ab}
#|P2Yn!uEX-9p1p>RU3_haQAcr)*~1Y18M6&ov${$10JJVSoJ@55zG8SO`pdq_9J!4hpO8%&<~x?fS>~ietq7H`(6$GhY!q_{V>XD^vF%=aMNKARKyTqW8R4!u
#|k1nXKN+9V~q^W>Hb_0r_QMRq7EH7CzPK*NN9u3xg9%_vBa!RSZQznzyDx7n*7|BD^y!>txQC@3I#rk0B86!47k=4aN8m)xzLK}AM-Z1EGG^!B`uafk?uXtS2
#|n~ox)Ku@(}UiauR0ZJdATQ0FrtcR8XmE%c=8U8C+ls*|DeHz-U_Qj~~iHigxRd*CM;Tp|p#pDb@5%C1-4Kq<2kvVk?A32L88bF-EHs-lz+ktt4f<hL|FzjwW
#|2?QQ?WKfOFkNGvo&&PO>0$6^?Pod}Bqlt3H9o^^XB5H4m6*|eD>8H|Y0k-f^!u$rFW*58W+*9DQRT}uccU1N&=QGDtgxR<yETC5XV)x!U`mMwX@v}~4*f`s3
#|YIlkw!L=5(YSzI}2`2_(;b%0@LYI{A^r3@kJJdwll!NgNk_vB(WT$qBlY>@8?+medDYC{=7N@0DyJeHMI@0WGqMoMH{y;Mw)0m5yb>WD!Y%c=f1Qon5&#qCD
#|w79e)CdBWe^Q5}BC|Df0V5J<jR?%0IZ}7;%mdZvV+iBhd_piH(x#SFLl$`9tU5+E`Z6%o4F6-UR{H~BIrtkKiL87EnEWG~M)zkx^QdXEht?Tl|uHOTCJHJg>
#|y0uF|7SUKJSAo;_L-i3Gdm<lvR#v<nXScmn{Q<Mo;}}Epcr7UqUnLc`H(Tns<foapuede`m_bzwjUXCKfOmzM@;v}{P@`gW<k;9?X8HXfgj(EuyY9g`*iGYp
#|D$Zd6W%5_o&#eG_Gf`w5>MP*eA8snsW#YF80|VhIgR4S6v3LqBXX<r6i=C23k12Z6+a$t_32I-UP{y*HCCM};d8h@J#plMQ|F?{HiZE{>32&_9?!>JI`iq)5
#|N;}5}GC%kA-wDXJ-0+BuzsInrJM*4Lfqf)=wdPJ%VQ}&;riPEq<rWr>)L2F+F+pdR;|qm$HB*Z}mOFF+=;eeXeyY%-cLEL82o~8r1xeMi$Wp$>x_D@#oFyW<
#|C|kbeYD#|wqf)$VGwPz#V9e-WFHZXyU0{!F`rytg;J<-IvcL8S?NN?J&&ghXjo7-4{&^XttBkKpOS;9{9lJKVZv5setW{L$mjB8s(XSk6N<L5CQg_&45&}IJ
#|a#*L9pbyv?ql~s`PacP(p+WF?d6#$~hj=XaSi@y56R^1cMrP=cQNXVq+t|O7Tw71oP8&YBEv(cXIxIigbHWGkx{<M(`v<_sR<jd`{-GwH4S~IELx$UE0?JS=
#|&@v%D!^6pm#W!{IiTq;Mb}(7KgEvR6<)*im(pJWHC`cmq*e-HAl|r~>){Dz_%TUFyDU>kQsuCpqd@M<2>^G0ll>*FPd@brsgZ*TC5cS)r4{0u9mEQ_Y4yyll
#|g+b9|=q0yzA8Jip<&0$hdnh?NM9VV@*Gt*AJD7uhM2AR#oUqMy_2a{jL*F+_{P7xA*P@Q2b`L?oHvO^++}}O|m07~?5sV`_(q-dbSMb`6bdecr+t->LC4eTX
#|*r5vL$W5bls%YVJOo>H`N+nb$bk;}6a*l=}&KO{ulX$zwW3WK+a+M7s$Xktgmt6y}Lr%+v;}~HSLiJAuVsi{TG(d97c&Gh~*;Mc*0?7+7FiRn@fRkWujlymL
#|)b7NDtH^<zF@Y{&0N(&)h`=z;+bl_T|HCkEM9%bPPkDLF-iu}8OdxqKe{kJrA9`XF`MP8pk{p~-wnNV0Mh105RHvC4S5#eB?;QAmVFyWBc-vQ5DIKqKcU|Fa
#|%wU+E!DQht0<*_KK*A0AhBS?4S)px?ghBHC(v~#xq0xwB&LwAV4=QPD{kLU5O2{e6FmjPqjG!fun*w4p-fB+SJZjEY$-@Ofv?x4yhOJKFB;*8y5H#d;*aSdq
#|vdF2%>8niQ%#ZwdFE)&yDj2H1gURuYFmGexpHtf>-uu>pkK<k)6fQ&*GvotVuOMd`=!tI^9=FbiQNDwN)gK{Kg^hDUC9p5f`LLqK9c<vrTX1S{`hOSqW%`+*
#|yQ2F1=PWcIcHZ^d8JyWHrSK?!|5KUsn!XjtDEDg>$+<Np6VPw=+J7qNO6|}V?$>Tfhotqq6(hi1Gh$IDfOFzU3Y2E?8Y#M3)A@C%bWd*hG)_h0RLo9JAy_n2
#|mN1+6NsbCteQl4cn)?~fB#~{COt6)>Gf<8M1O{{$s)_&2ji7Z~kk6tEORFDZxAnku7C1Uur1(DPK@r40fO#UL`WgZhX4oqN)|Ef-&08&nD-7DgC&-%RHT)7u
#|7N0_LIn`9KECGIkd7RK-Y2{4!oa)+v+*EuXHT5$!5hCi&6cSRdMl)!0Bs@e{^VCIlBd!&7Ca#9f3wSTv5T4;dJeXZ?lOg?lcu>hts$xCJq?!VWc=e$gh>?p`
#|_=v<D=wJ|LX;F<amgtejz*67zFV)*le;PQ9#=RaYP7xpvr=Pjj;<^f<Th{rM*gLUo+nlXTxr?B9HA+ote7`qT9sG1O$Q{*k*~y_cR@-{V<XEjp-j4oSm_Y>*
#|5Kil<4?Zm<##nkq{!4OBN@eHBT&bv-l@A9P#EIms*8R-hWEe_frZO@J5;j~l^?RQqer|!VAcEI1+OZRqCtqtzJ};0N$;$_?JA5^!)iL(&mO=~K>OG22Z{BUH
#|CoM{%6;uNwTln3hZ91)$D4Ry<9n?Wvx)<j$mchTN)W1_{o}Jc^x7Xs=kbO|_XcE-nn6l9-?QgwP`Yj&`s&J345VJz0syZcL$7R}%>f~ift{F|bQ~o{=(u)Hk
#|<CLVz{x3p!FAlqve@QcnHunWRM<%l4Rp!fU4)WP%p1P`;ayKS6PY`pNB;NO*GOcM=5K+N+B$dc)%f}&hi!!i}=dY)DrN&?mN8i`F(SGdD2G#4<cdWrosHJ4s
#|Ld)x*<W%<i%T|kTPeuD<eig=Z2@zGTDBVe0O24s(3f;@cAx~awD8jjr4S2Il1R1c8`cdXmw!p?Mn91z7C|(OLz>x}i$DY10mI6xvfDNqHahu$tRgnW?f%{v9
#|<l16>1}UMl8XK_70Y4c8`IE4)0~f839Z4zqL0FJb|9NCDP7Pi~pIlLhlFK{?VGQaE`Xu=5Z00k8+FtL(psP&Zdi@iXe1sk?97P@mgpk+<BAw^!*-pkcWA?{i
#|Rl;1T#EBPih0kQvkB!<Vao~|VAa)P$Nm<$i7du>fVo#*%y8=R*O%@?!PaI_YyDSNXD1)`Mnj(s~M)lIRal-uDSL)I!Y~PDpnN7&!;zms$t+SRq($P3DuBtZN
#|HJ!>+75JglsX!l#DGEL#>L$NYQ6aFcE*Xys5<^AGXD1Y}4SAKWieB%4655UE&@51jHD&B^Q0A;Y%hS^>2oh0ybw9|}gZ~Wbep+Q4BiJ){ZKV&_8L1iPo(vzg
#|?b=A;i%)t1yqFfB-FAnG_`94xc4pJG`EF4dZ<Qz1u6CEVyRnzhA(9K!a-i4~XxT8QOROJgP`WJVJo^p4*IEd>nlKwl-Ye+X9h=qu90!jK6A%YfMBfiX7X2@&
#|e?g{NtuG&Ug=f-RtN!Jx1Q|FvGxOagC%P3<A_RIKIit1o<+i;U)C|^kWC)VCslt(en1pgyYHW*)8p)|1KN0SSRWQ)1of1V>+`tr-7-q(TbW?oDsCjkAzK?~B
#|=yG8uds3P}tlC4m%gvO&r*u8<7)wC4MWp?z_cP^b>n;veKh4uw1C-81tSEO6O#o9_*$Im@$tB~h3JnA8fzi*+S7je|1Do%&@gbYE2~+o*V~f&R_cfr^LRKr;
#|X-yGNEYfKWKvDJrM#?z!t@4d&sdCKc5&Z?zT$Hb)Zd>QLDZ{v-WqGOp30&zEJL7;)jlX85G^upf`a#%^UpFk0Nh2OrZFak#B$EFy^s7s#n&G|rWUzWD!ad-W
#|oe7f#ziSLU#D0M5#5mg4({bPQH(XzLGlCrc9BHiq`QKBoNIPNWpx}MjK)hm|MRia0gf>m!joVn|0_R4@pSs@^hNk)TIQ-6NnaP^)`Pra;TWL)~Kal7IU<ny5
#|uWFLz!ZIgV5HwJg%UrsnM#7*s4_-FIayH)K@-z~8Npqkayj0jJ(4ihua7R4ZkIUIhX)mytLAMz;9JSke=+0}jeJWH5u`(BvdA7;De=#3On8A3IEn9MUvRrSF
#|T8xWOW!+HVOerap4}|0CnW4<dtz|0(g8r8Amb!SQXzoP`1J)g8D<2c(i4)Ulhp|bMDo?QZ%Xu|d<?v5Rqn)V|z0lqVJ+J#gt_yDdWfTcZdpUutY((HHFde>_
#|7;%SxOZvP`0wbsvqI_(O@t(G8RxIc0A@K?i@)`>PMA)b?oeS47Hf+k32XFGoP*QHNK)G2utq?aK7IMH{j`j`VLq@@f3w)fo1-Poi#O9s@?Rt`9ABZnO0o=mw
#|IT;@RLTfL^^13H{&QTjz0;U->DnL-YT>yyk;{rt({rp0_QZFSXe){DMU!oE(oXMmr545hD3WI{r{j_6eAe-v;1AwIy!K~1|@_@nGr_X&^_E4&YI|H~Fdx=l<
#|;2Jn!=ag@990)SCw0Xtb?4<E3SZfHL0V{Z^Qubh^eJe*#l`I=M><6xv1#kmu$04mq1^m3<?L_+RwF&&?n3!I{h!=!f9C*9tEw1DUoul}t{hT#(sPlf@U}ibU
#|<lF*QvPiSRWP-eogui=t{3<D7I0*c5S0cFu*MqFG;LEh-MWEOp*2<XI8W2Jr*2hAHU&nkqR7v<Gat^Xm*5c^y8oNHz_Q>{Q4G!~RvtY@>f$5f7NIFq4Hz+5`
#|8z^s&wvcCf1Q@9Gedwl(YH3sq?Mn*FQ&gJm$=Iizv2W0$q~_!_<WLVj@oX^WaAfu!c|lnW57bcSL>{`kL`7l{R2Q(&KkeabZr@~q`~x~%CK()BWT{=B&`R08
#|ffT@$XcEcxQ)m_1b{qxV<_B~H3-tphaVi;aCSR)=PJ?UzahNRd(%oUD$A&Wks2Lu&75cd8cpGoBM%Y+n&fvIxWS2^vRTOt?CLiYZL;Kz^^-%BN5f2tww2il2
#|?weCpci*%DHRH(?t&|4HQlswm{#@)aT6(B20Iwv`JXB?+q7?qBbJ`p{{VR9Lv4?~%`{iv*!8}WfBVQb!f~2wFCa~lSF^`}fqYN7PaC)Ity8n-wk$^uba_9Xl
#|XVep(L+!1gz204FTQU(D<h5r1{qmz;L@)e3%3c$b*|f9Cu3KzpzK>@(O~-?mxzEsD%pvciwB@-MWwRZth9#`M#S}x$5x50cXPvDc1}(tT-6sTLY)WHK&?wnZ
#|{S;BTVey<XO`Huj(vAZg*E99Wta=OJg1LRL9t#1k4Jqos&)n8grokE%)Ty)M?NtPv)qfNhjap*zzVf)|j>ogz8V)^ZCiYqQ*U1VvxRJmy1V>hk$8^u??!H*}
#|V@N-(Bb3GJKmPTFgergJ3cO45JXnHGt8`rBlqxmb^6v;+N25zpRjMA|+~<I>lYTO=4Q7onfZQp3;(tozH<Y6fLbT8qq2k|Sim$XVrZ?x~_@#=;yVmD#DcpmC
#|)@;|6gyD(&cZOVZ<f6NW&hCCWpPwPYgK!tH8&cbprdA3TV?=ng(zEMPblLxqsY=zX%x^5S1yV)IWdzGM=~=%#rUf@WJ5s$N`1f{nvi#L%!HqURJSp`+B&_zy
#|9WX22f-jSn=-T=$X|Q2i!W<PQP)F2-v^>e$Juvm#0Ew%5z|2^wdR1;qX3htcKZ^A<99ET~lO9%?Z|Y}k(Yxg=NjG`gMEQgjQ5&M;;Q0KLb6RMUsW#yPRu{b8
#|pUV1l>sI$RII#MXL5qr>;R1VcZF1*?{}_^6y=u6nu7-i;r3-Z%<K&nJ8oMi?G*n}l<aNw|9iXw6XTrHtMGds1I-J^jl)rU#xTC?6`Dz*-;rt3&9rBa?jkutZ
#|Ee=VLZX+cEpdnpw8Tin1e(ETz5Wv}_xe1R8!=Owvx~>*fg$zAviiT;9u(p2>l4#AMy_j-};F}wXo3YQLznE!yb8^i?E8ERM<+3x7K}mc!)qJxzz;^G_Kt_Gx
#|66BlgUIf1J`y$?n$PC=Y>n$%8f1q3hsfR7J_G3;7A`rm47nv78b?nr^F*A}Z2~zEYP}Im=)&xS)k7XQfLY5_drD0`i&I&twsiE*nW&Vt0O8eg5G@B4MvyYYU
#|jWsAMtC^!3aGX!jYGWFAL*SvFzsMKeY*u@0DHF~ZXaxem@NJ7ix4nUJ>v>t8a9GOih6+l(NV0K%yt%ChfLN02GuJ4=-?(6U#8sr~_7?a1Dhbo)6tMXcKjMGo
#|swA$$^kto`a&_x4)ctIPVj6Xm-iKolAp(kEFR#v{xunNJ^&UMa#CQXskrRB;!M4%6s%k`4wP3<$Yq3f6Iu3&`!qEJ-23*BHX3}hZew}ygN8uvrx`407ox1v@
#|ABY!Ub>nNj@^}ZQl9U{vx;9HkrVS{2u{E^)9-_4TJiRq;9}TWxU;PP1ImmAiTXOK<elung(5qwExaubwD)SM_?PHcdpz`e2gc&PFfr@IFp2r>lKfKq^c1gdw
#|b&nVrBBGkrGOqM7uP;uOeGuM?X&LwgB*M9ulpO^*PW4@S=f0qA@@8%0;EaXFlB8??8}>tJ107KNrO0w)_Q^HIOBku~XXF<95K@wp11fd*3s(KXP5`-s=LC3c
#|Eo8$IO~qTd{$h5kOT9t$mPbYJtIMAxtm#rQa8SXDeDql)lSxsJvGZwfztq>!_nce2g5aEzwS;&5+IvEXA{fd^#}>43CT42mtw~2u5+M25qEB(hmUnVg(>vta
#|Lku;kk*UYx`?Q1v=v4RbEC~Q;|CP&cIp?sHh`0xKzF(6rjJgHc*_Xlqfs%Jj-b+#im?~5Z8q`Mc^+xMQ>U#iPtD~Vf&dYRrKBWWq_cHq>uK?sIA0!N{JA$0(
#|!6A*-gDV^)7O)i&ov34K$`s6lBW((Ka4K~x?HooZB1e*^QTyC2Pf-t^CCix!XR;K`Rd`zVE_{b%CIP~kIs)<@6SaKFf^@{U!^Y>;;l5J46c+--hq$qR(4MvU
#|$)Ova^Ih{4W9h?<3wy*upMmtwk`Y@jJlp#Df|02lU8=nbO4wCeCP?2`WTDejIj4s*_AzVI*27@aQ6*H1e^wqX6Z{7vZ!LF-q09~BVdOrAk)K71?Scx+CHW4?
#|g^Z}nwf~AMLtHKjE-yGqgX^6PCOQbB?$RIN9<Fa|4I5#0j+7a}(0EiX5~0(pY4wP$K?4-!_h|yzb?|yR^&e+alj%W9OtHos8F>cf@rc`<e0!R2(z=o!x-*we
#|JTyxg`W~zN^|MPJ<<>BGSff;^%xL@4YbzYx0?w?jF0_kEgnAb(lU?8pO(0L)KY?fnSr9Ax9&tQ(Pds4g@dI^*eisL4@hcH#uKgD02?RRx!1lz{|9a#SAXu!4
#|E|0#KSW?d>1<4Rwnj#dD9|_`s;=F!ETc1g}yV*k1j4dOXwa%4{&qfL>+vWD1`#No0Z=h1O=GRdx<QGPfmXzPQWM*7`s39);mT9h;?r!#uouhM^yM?-DhI9^e
#|!fchJ(znkD$P=zy6~YqB=sj)w>2+Q()@4m_%QqMdOcD9mjSg*m4PIvxs*%O^*ERjgeSt%xh<d))#foY|Q-c!vBoaPe&PSkj>2oOf8=JpqS`xc=CZXn+l9)V^
#|X6XpD&?Zi*ZjW4iH05L%T>c9JuFNjeWnnC&da$WHdMy-zzF7XhlKu{LWrCCV-#i}>n+sWyC5Y>aVL4i;1^0m0hsgVgkIn!E-~i4YDR5BB_KXJTHW$T+z61le
#|#a>p(B9fCayMB|4Mbj65s~E{O2=>@hyy=Y1{?MaoD+8$6d_q56pPk&LriFeIG`&%sL$@%py%<>;+P*crFwHi~NlBapaxdAvT2O!l`~KIE)J$NogU=}1>et{;
#|e#{pSNr82LG2isWPcpo^wFZ-Nv@Zv~YB*ySyMmRrYN|hS1p9T;-nxt;A8d;L6+MQ_b}AFFlV!)x?^e|;K{#y4I1rzgB{&#=G91b?^IeU%+-rTx?3>ab!igEM
#|)wWU|w>2;KY^eWvR;Vyi^3FZTscrP>0{E}+ifDKxfK2XT9YW~)M|s<p;xBQHllTwb)D~+6l{ZL*@Il=U&3XVJ`2@r+vNQRka??u;6(rNM4}Bo2kUQ+y5e_v%
#|b-Vd(__h%(><HXZY3|eeUQ%z=5V5)udV{A~XapMK3rWz*g1ue{Bqzadm+U=i&Q^&yVrnTnwdHJ6oks@J@{SS=+QihkwBGt0jip-v5{I22VKH7C^h<>_pJd+B
#|=}6`<>ZYEbl<lQ9bEoFu&K>kbu5~_tkRUou@K|2+TvGd)ETL*k6_TJbgM148`bU8)cZ^y5eWhtRlxl#71*>aAJjTR<GFErD%afzRucH*}Pe!xQtUb?yfYIx^
#|NA!c!P?f}RR-n!WpaAy&KD@cxB;((jK<+hy%`RBz%a?gjZnVoK*wevgBzvYO@#M<UDx&)cSPr)N-QVT{gh%l%=(7wEbiGp9+kaGv5KMPD-BGJPq86aqE-dIC
#|tI9tEtT%^<-6EWKVk>I#*JW8BF93urgV&9}dbs3U%Y<Wylr$6mTfmMs;?Nqf;gH8lEOb*XRviM03sb+zP;M(guK#CusxVM2pWRJIJKfu#O7&sVsgj~%E~oTP
#|3j3~{MP@fDo)Zg(5zHGLG0<YaFg|UcoA$6_b+ZNL-kCHBqR&*w(bk12qWGFFytD$GC{>;s+<%<~{ANDnx%!4qBjlhB0|fZ4Xliy6_1c_<;l}wP3q(p1nPIFI
#|VF>DyXuZepFrO2P1djSl{1hh8`P&~miM2LTy9Bf3YHwgF#Q=lDh1HKG^Io?GTLrlXU7?yYP#WJxX~?^qT+S?CSR0KuW$3MSw{>OME!h>+Rn<-dR0VGNa-rtP
#|s#Q3IS@AvAIE`vV{o~tW4Z!N5yS6hydA(Wav2f_O6JfE3Lq0LTS5seNg#zDO>6~pHMo&)jkd$es37jSN>5nw+v8C&%bF7$nY7EAVXZ!Nmv+LvPpg%^(zckj(
#|&ar!Ef{Jg*N&|=9pY4+T+|ALEZQ(<mSdhOh5s^BV$)rQ&DviO-Ul_ZI-uw(M7uG9McIhL*DxN{DX966j=wCb%-WK<ht|2Ze+R7R`*kAPOvq}iZ_!p%?hEXnJ
#|Z8U*r+t8p>JazprtZn=4WYVQcLUjA8VD3uK!q;yU0@Z~=)w}p_L1W|ObkrsAuPg?zC$A}fM8PV0dKa0bkcT9}!}G6Hr2bCWwy9|?dJUU+ZS%vH9FhEgDtz#U
#|ie;T1<M^*}${@IWu$ATshX}Ptu4F(ecYF$qDn?0<AHK$8SU}bCfxjFEgrfKV@HY!Hr0e`0mXwADU<`^G>uJG$+6ws`I4BH6m?GrJ;PNvNp;yWf;qgN}n*4I2
#|6E!q)C7fe7=6p+mLNI0PikeF`MG%I$zw$mg%$H(U7WH}hTru)uD6PlO^Q0*4d2$k?E*osCdRso#0+ZHM8f_WX3;ZlZQi64x&23^sx9YCT=J05ZpB#$(Xuli7
#|55nfz6b~!DqYJL46{bJ2?q#u0iFe&^?d-gb<wp#^<}h2T9{MM~|G7KPrxDFZ8BdFlwVft=9~Omq<t7+zG)XavB$U;x8|V$HeC+kJ7Eon^#q<p0z0<^hQ0mib
#|?(R*ibmwX2ktMgZS6cmwFTCjNGFdlBmffXxVVxzaD?<aNrE<PV2d*CVkmCq}SOb!v15A&|ND4dy&+x}!It{PV4;yuAwoa?hH#0^IS_!}j&d2Le28z>12*3?H
#|E^(gFvsE|jq~SmJ2zb|@D|v(^T*`O$PubFmE)$*jR_3qKfTxRS38lbIYTX2<+iL?<$ln|-gR^ESrn&9Fs)(;bt9<K1S1m0q=OfM=G=R9d(UtYumt4<?vql)E
#|T7_^}PbjpZE4FMlOUGJmdHP!Xf&pK9u$wOJLt#8u9F{_TGf5L;Fj?-qcMFc}!5hB>gebGk!vE7jrnjDK+w*jWP~4n%x!IHsg;`9(cpo%bDBi}u$Y4LeD#;Vy
#|)P5NSzpQ#v)Wt7gR%31b3_&cm+l`<TooqTrNlBn1JXZZ;mL0xmftqG>wAMb$0E~WAdCsGd*=F53p9|M#kkSAQTaxQZx+^LbSL48sYEXsINgfo)U>b`2444P~
#|hOg0bC9j7$0pzn9#B$EcreJY&JXR%uCf`GVm+Iu)L0|h)u87##l+@+g)Yh>|Nv-la?iPxG>!eVs*nJgb_rO$jsMsn|TC{j&5fss(tZHx}#j%4GN{X6Z{azEp
#|6)8KK-g7AF?U(ECg8t#-00000TAF@gx%q0000E7P0pE)R8S7qqvBYQl0ssI200dcD
# END v21-smh-pullback-20270102
