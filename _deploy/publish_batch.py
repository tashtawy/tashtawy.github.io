# -*- coding: utf-8 -*-
import base64
NEED_B64 = "IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KaW1wb3J0IGpzb24sIHJlLCBodG1sCgpkZWYgZXNjKHMpOiByZXR1cm4gaHRtbC5lc2NhcGUoc3RyKHMpLCBxdW90ZT1UcnVlKQpEQVRBID0ganNvbi5sb2FkKG9wZW4oJy90bXAvZGF0YS5qc29uJywgZW5jb2Rpbmc9J3V0Zi04JykpCml0ZW1zID0gREFUQVsnaXRlbXMnXQpCWSA9IHt4WydpZCddOiB4IGZvciB4IGluIGl0ZW1zfQoKZGVmIHN1YihjLCBzKToKICAgIHJldHVybiBbeCBmb3IgeCBpbiBpdGVtcyBpZiB4WydjJ10gPT0gYyBhbmQgeC5nZXQoJ3MnKSA9PSBzXQpkZWYgaWRzKGxzdCk6CiAgICByZXR1cm4gW0JZW2ldIGZvciBpIGluIGxzdCBpZiBpIGluIEJZXQoKR09WID0gJy9tYXNhbGVoLWhva291bWl5YS5odG1sJwpPRkZJQ0UgPSAwCgpHUk9VUFMgPSBbCiAoJ9mI2LHZgiDZiNmF2LXYp9mE2K0g2K3Zg9mI2YXZitipJywgWwogICAoJ9io2LfYp9mC2Kkg2LHZgtmFINmC2YjZhdmKINij2Ygg2LTZh9in2K/YqSDZhdmK2YTYp9ivJywgc3ViKCfZhdi12KfZhNitINit2YPZiNmF2YrYqSDZiNiu2K/Zhdin2Kog2LnYp9mF2KknLCAn2LPYrNmEINmF2K/ZhtmKJyksIEdPViwgJ9in2YTYs9is2YQg2KfZhNmF2K/ZhtmKINmB2Yog2YXYr9mK2YbYqSDYo9io2YjYqti02KonKSwKICAgKCfYqtmI2KvZitmCINi52YLYryDYo9mIINi02YfYsSDYudmC2KfYsdmKJywgc3ViKCfZhdi12KfZhNitINit2YPZiNmF2YrYqSDZiNiu2K/Zhdin2Kog2LnYp9mF2KknLCAn2LTZh9ixINi52YLYp9ix2YonKSwgR09WLCAn2YXZg9iq2Kgg2KfZhNi02YfYsSDYp9mE2LnZgtin2LHZiiDZiNin2YTYqtmI2KvZitmCJyksCiAgICgn2KzZiNin2LIg2LPZgdix2Iwg2KrYtdiv2YrZgtiMINiq2YjZg9mK2YTYjCDYqtij2LTZitix2KknLCBpZHMoW09GRklDRV0pLCAnL2IvMC5odG1sJywgJ9mF2YPYqtioINin2YTYqNi12YXYqSDYp9mE2LHYp9im2K/YqSDZhNmE2K7Yr9mF2KfYqiDYp9mE2K3Zg9mI2YXZitipJyksCiAgICgn2KrYsdiu2YrYtSDZhdit2YQg2KPZiCDYqNmG2KfYoSDYo9mIINil2LTYutin2YTYp9iqJywgc3ViKCfZhdi12KfZhNitINit2YPZiNmF2YrYqSDZiNiu2K/Zhdin2Kog2LnYp9mF2KknLCAn2YjYrdiv2Kkg2YXYrdmE2YrYqScpLCBHT1YsICfYp9mE2YjYrdiv2Kkg2KfZhNmF2K3ZhNmK2KknKSwKICAgKCfZhdit2LbYsSDYo9mIINmC2LPZhSDYtNix2LfYqScsIHN1Yign2YXYtdin2YTYrSDYrdmD2YjZhdmK2Kkg2YjYrtiv2YXYp9iqINi52KfZhdipJywgJ9mC2LPZhSDYtNix2LfYqScpLCBHT1YsICfZhdix2YPYsiDYtNix2LfYqSDYo9io2YjYqti02KonKSwKICAgKCfZhdiz2KrYtNmB2Ykg2K3Zg9mI2YXZiiDYo9mIINi32YjYp9ix2KYnLCBzdWIoJ9mF2LXYp9mE2K0g2K3Zg9mI2YXZitipINmI2K7Yr9mF2KfYqiDYudin2YXYqScsICfZhdiz2KrYtNmB2Ykg2K3Zg9mI2YXZiicpLCBHT1YsICfZhdiz2KrYtNmB2Ykg2KPYqNmI2KrYtNiqINin2YTZhdix2YPYstmKJyksCiBdKSwKICgn2LXYrdipJywgWwogICAoJ9iv2YPYqtmI2LEg2KPYs9mG2KfZhicsIHN1Yign2LnZitin2K/Yp9iqINmI2KPYt9io2KfYoScsICfYo9iz2YbYp9mGJyksICcvYy9jbGluaWNzLmh0bWwnLCAnJyksCiAgICgn2K/Zg9iq2YjYsSDZhtiz2KfYoSDZiNiq2YjZhNmK2K8nLCBzdWIoJ9i52YrYp9iv2KfYqiDZiNij2LfYqNin2KEnLCAn2YbYs9in2KEg2YjYqtmI2YTZitivJyksICcvYy9jbGluaWNzLmh0bWwnLCAnJyksCiAgICgn2K/Zg9iq2YjYsSDYo9i32YHYp9mEJywgc3ViKCfYudmK2KfYr9in2Kog2YjYo9i32KjYp9ihJywgJ9ij2LfZgdin2YQnKSwgJy9jL2NsaW5pY3MuaHRtbCcsICcnKSwKICAgKCfYudmK2YjZhicsIHN1Yign2LnZitin2K/Yp9iqINmI2KPYt9io2KfYoScsICfYt9ioINmI2KzYsdin2K3YqSDYp9mE2LnZitmI2YYnKSwgJy9jL2NsaW5pY3MuaHRtbCcsICcnKSwKICAgKCfYudi42KfZhScsIHN1Yign2LnZitin2K/Yp9iqINmI2KPYt9io2KfYoScsICfYudi42KfZhScpLCAnL2MvY2xpbmljcy5odG1sJywgJycpLAogICAoJ9io2KfYt9mG2Kkg2YjZgtmE2KgnLCBzdWIoJ9i52YrYp9iv2KfYqiDZiNij2LfYqNin2KEnLCAn2KjYp9i32YbYqSDZiNmC2YTYqCcpLCAnL2MvY2xpbmljcy5odG1sJywgJycpLAogICAoJ9mF2K4g2YjYo9i52LXYp9ioJywgc3ViKCfYudmK2KfYr9in2Kog2YjYo9i32KjYp9ihJywgJ9mF2K4g2YjYo9i52LXYp9ioJyksICcvYy9jbGluaWNzLmh0bWwnLCAnJyksCiAgICgn2KrYrdin2YTZitmEINi32KjZitipJywgc3ViKCfYudmK2KfYr9in2Kog2YjYo9i32KjYp9ihJywgJ9mF2LnYp9mF2YQg2KrYrdin2YTZitmEJyksICcvYy9jbGluaWNzLmh0bWwnLCAnJyksCiAgICgn2KPYtNi52KknLCBzdWIoJ9i52YrYp9iv2KfYqiDZiNij2LfYqNin2KEnLCAn2KPYtNi52KknKSwgJy9jL2NsaW5pY3MuaHRtbCcsICcnKSwKICAgKCfYqtiu2KfYt9ioJywgc3ViKCfYudmK2KfYr9in2Kog2YjYo9i32KjYp9ihJywgJ9mF2LHZg9iyINiq2K7Yp9i32KgnKSwgJy9jL2NsaW5pY3MuaHRtbCcsICcnKSwKICAgKCfYudmE2KfYrCDYt9io2YrYudmKINmI2KrYo9mH2YrZhCcsIHN1Yign2LnZitin2K/Yp9iqINmI2KPYt9io2KfYoScsICfYudmE2KfYrCDYt9io2YrYudmKJyksICcvYy9jbGluaWNzLmh0bWwnLCAnJyksCiAgICgn2LXZitiv2YTZitipJywgc3ViKCfYtdmK2K/ZhNmK2KfYqicsICfYtdmK2K/ZhNmK2KknKSwgJy9jL3BoYXJtYWNpZXMuaHRtbCcsICcnKSwKIF0pLAogKCfYqti52YTZitmFJywgWwogICAoJ9mF2K/Ysdiz2KknLCBzdWIoJ9iq2LnZhNmK2YUg2YjYqtiv2LHZitioJywgJ9mF2K/Ysdiz2KknKSwgJy9jL21hZGFyaXMuaHRtbCcsICcnKSwKICAgKCfYrdi22KfZhtipJywgc3ViKCfYqti52YTZitmFINmI2KrYr9ix2YrYqCcsICfYrdi22KfZhtipJyksICcvYy9oYWRhbmEuaHRtbCcsICcnKSwKICAgKCfYr9ix2YjYsyDZiNmF2LHYp9mD2LIg2KrYudmE2YrZhdmK2KknLCBzdWIoJ9iq2LnZhNmK2YUg2YjYqtiv2LHZitioJywgJ9mF2LHZg9iyINiq2LnZhNmK2YXZiicpLCAnL2MvZWR1Y2F0aW9uLmh0bWwnLCAnJyksCiBdKSwKICgn2KjZitiqINmI2KrYtNi32YrYqCcsIFsKICAgKCfYs9mK2LHYp9mF2YrZgyDZiNio2YjYsdiz2YTZitmGJywgc3ViKCfZhdiq2KfYrNixJywgJ9iz2YrYsdin2YXZitmDJyksICcvYy9jZXJhbWljcy5odG1sJywgJycpLAogICAoJ9iv2YfYp9mG2KfYqicsIHN1Yign2YXZiNin2K8g2KjZhtin2KEg2YjYudiv2K8nLCAn2K/Zh9in2YbYp9iqJyksICcvYy9jZXJhbWljcy5odG1sJywgJycpLAogICAoJ9mG2KzZgSDZiNil2LbYp9ih2KknLCBzdWIoJ9mF2KrYp9is2LEnLCAn2YbYrNmBINmI2KXYttin2KHYqScpLCAnL2MvY2VyYW1pY3MuaHRtbCcsICcnKSwKICAgKCfYo9ir2KfYqyDZiNmG2KzYp9ix2KknLCBzdWIoJ9mF2KrYp9is2LEnLCAn2KPYq9in2Ksg2YjZhtis2KfYsdipJyksICcvYy9zdG9yZXMuaHRtbCcsICcnKSwKICAgKCfZhdmI2KfYryDYqNmG2KfYoSDZiNmF2LnYr9in2KonLCBzdWIoJ9mF2YjYp9ivINio2YbYp9ihINmI2LnYr9ivJywgJ9mF2LnYr9in2Kog2KjZhtin2KEg2YjYsdmKJyksICcvYy9idWlsZGluZy1tYXRlcmlhbHMuaHRtbCcsICcnKSwKIF0pLAogKCfYo9mD2YQg2YjYtNix2KgnLCBbCiAgICgn2YXYt9i52YUg2KPZiCDZg9in2YHZitmHJywgW3ggZm9yIHggaW4gaXRlbXMgaWYgeFsnYyddID09ICfZhdi32KfYudmFINmI2YPYp9mB2YrZh9in2KonXSwgJy9jL3Jlc3RhdXJhbnRzLmh0bWwnLCAnJyksCiAgICgn2YXYtNmI2YrYp9iqINmI2KPYt9io2KfZgiDZhNit2YjZhScsIHN1Yign2YXYt9in2LnZhSDZiNmD2KfZgdmK2YfYp9iqJywgJ9mF2LTZiNmK2KfYqiDZiNij2LfYqNin2YIg2YTYrdmI2YUnKSwgJy9jL3Jlc3RhdXJhbnRzLmh0bWwnLCAnJyksCiAgICgn2KPYs9mF2KfZgyDZiNmF2YLZhNmK2KfYqicsIHN1Yign2YXYt9in2LnZhSDZiNmD2KfZgdmK2YfYp9iqJywgJ9ij2LPZhdin2YMg2YjZhdmC2YTZitin2KonKSwgJy9jL3Jlc3RhdXJhbnRzLmh0bWwnLCAnJyksCiAgICgn2K3ZhNmI2KfZhtmKINmI2YXYrtio2LInLCBzdWIoJ9mF2KrYp9is2LEnLCAn2K3ZhNmI2KfZhtmKINmI2YXYrtio2LInKSwgJy9jL3Jlc3RhdXJhbnRzLmh0bWwnLCAnJyksCiAgICgn2YHYsdin2K4g2KjZhNiv2YonLCBzdWIoJ9mF2KrYp9is2LEnLCAn2YHYsdin2K4g2KjZhNiv2YonKSwgJy9jL3BvdWx0cnktZmlzaC5odG1sJywgJycpLAogICAoJ9ij2LPZhdin2YMg2YbZitmEJywgc3ViKCfZhdiq2KfYrNixJywgJ9ij2LPZhdin2YMnKSwgJy9jL3BvdWx0cnktZmlzaC5odG1sJywgJycpLAogICAoJ9iz2YjYqNixINmF2KfYsdmD2Kog2YjYqNmC2KfZhNipJywgc3ViKCfZhdiq2KfYrNixJywgJ9iz2YjYqNixINmF2KfYsdmD2KonKSArIHN1Yign2YXYqtin2KzYsScsICfYqNmC2KfZhNipINmI2LPZiNio2LEg2YXYp9ix2YPYqicpLCAnL2Mvc3RvcmVzLmh0bWwnLCAnJyksCiAgICgn2YXZhti42YHYp9iqINmI2YXYqNmK2K/Yp9iqJywgc3ViKCfZhdiq2KfYrNixJywgJ9mF2YbYuNmB2KfYqiDZiNmF2KjZitiv2KfYqicpLCAnL2Mvc3RvcmVzLmh0bWwnLCAnJyksCiBdKSwKICgn2LnYsdio2YrYp9iqJywgWwogICAoJ9mC2LfYuSDYutmK2KfYsSDYs9mK2KfYsdin2KonLCBzdWIoJ9iz2YrYp9ix2KfYqiDZiNiu2K/Zhdin2KrZh9inJywgJ9mC2LfYuSDYutmK2KfYsSDYs9mK2KfYsdin2KonKSwgJy9jL2NhcnMuaHRtbCcsICcnKSwKICAgKCfZhdi52LHYtiDYs9mK2KfYsdin2KonLCBzdWIoJ9iz2YrYp9ix2KfYqiDZiNiu2K/Zhdin2KrZh9inJywgJ9mF2LnYsdi2INiz2YrYp9ix2KfYqicpLCAnL2MvY2Fycy5odG1sJywgJycpLAogICAoJ9i62LPZitmEINiz2YrYp9ix2KfYqicsIHN1Yign2K7Yr9mF2KfYqicsICfYutiz2YrZhCDYs9mK2KfYsdin2KonKSwgJy9jL3NlcnZpY2VzLmh0bWwnLCAnJyksCiBdKSwKICgn2K7Yr9mF2KfYqiDZiNmF2K3ZhNin2KonLCBbCiAgICgn2YXZiNio2KfZitmE2KfYqiDZiNil2YPYs9iz2YjYp9ix2KfYqicsIHN1Yign2YXYqtin2KzYsScsICfZhdmI2KjYp9mK2YTYp9iqINmI2KXZg9iz2LPZiNin2LHYp9iqJyksICcvYy9tb2JpbGUuaHRtbCcsICcnKSwKICAgKCfZhdmE2KfYqNizINmI2KPYrdiw2YrYqScsIHN1Yign2YXYqtin2KzYsScsICfZhdmE2KfYqNizINmI2KPYrdiw2YrYqScpLCAnL2MvbWFsYWJlcy5odG1sJywgJycpLAogICAoJ9ij2KzZh9iy2Kkg2YPZh9ix2KjYp9im2YrYqSDZiNij2K/ZiNin2Kog2YXZhtiy2YTZitipJywgc3ViKCfZhdiq2KfYrNixJywgJ9ij2KzZh9iy2Kkg2YPZh9ix2KjYp9im2YrYqScpICsgc3ViKCfZhdiq2KfYrNixJywgJ9ij2K/ZiNin2Kog2YXZhtiy2YTZitipJyksICcvYy9zdG9yZXMuaHRtbCcsICcnKSwKICAgKCfZhdi62LPZhNipINmF2YTYp9io2LMnLCBzdWIoJ9iu2K/Zhdin2KonLCAn2YXYutiz2YTYqSDZhdmE2KfYqNizJyksICcvYy9zZXJ2aWNlcy5odG1sJywgJycpLAogICAoJ9mF2K3Yp9mF2YonLCBbeCBmb3IgeCBpbiBpdGVtcyBpZiB4WydjJ10gPT0gJ9mF2YPYp9iq2Kgg2YXYrdin2YXZitmGJ10sICcvYy9sYXd5ZXJzLmh0bWwnLCAnJyksCiAgICgn2YXZg9iq2Kgg2YfZhtiv2LPZiicsIHN1Yign2YXZg9in2KrYqCDZiNi02LHZg9in2KonLCAn2KfYs9iq2LTYp9ix2KfYqiDZh9mG2K/Ys9mK2KknKSwgJy9jL2NvbXBhbmllcy5odG1sJywgJycpLAogICAoJ9i52YLYp9ix2KfYqicsIHN1Yign2LnZgtin2LHYp9iqJywgJ9iq2LPZiNmK2YIg2LnZgtin2LHZiicpICsgc3ViKCfYudmC2KfYsdin2KonLCAn2KfYs9iq2KvZhdin2LEg2LnZgtin2LHZiicpLCAnL2MvcmVhbGVzdGF0ZS5odG1sJywgJycpLAogICAoJ9is2YrZhSDZiNix2YrYp9i22KknLCBzdWIoJ9ix2YrYp9i22Kkg2YjZhNmK2KfZgtipJywgJ9is2YrZhSDZiNmE2YrYp9mC2KknKSArIHN1Yign2LHZitin2LbYqSDZiNmE2YrYp9mC2KknLCAn2KzZitmFL9iq2LHZgdmK2YcnKSwgJy9jL2d5bS5odG1sJywgJycpLAogICAoJ9io2YbZgyDYo9mIINin2KrYtdin2YTYp9iqJywgc3ViKCfYrtiv2YXYp9iqINi52KfZhdipJywgJ9io2YbZgycpICsgc3ViKCfYrtiv2YXYp9iqINi52KfZhdipJywgJ9in2KrYtdin2YTYp9iqJyksICcvYy9wdWJsaWMtc2VydmljZXMuaHRtbCcsICcnKSwKICAgKCfZg9mI2KfZgdmK2LEg2YjYrdmE2KfZgtipJywgW10sICcvYy9zdG9yZXMuaHRtbCcsICcnKSwKIF0pLApdCgpkZWYgY2FyZChsYWJlbCwgbWF0Y2hlcywgcGFnZSwgbm90ZSk6CiAgICBpZiBwYWdlID09IEdPVjoKICAgICAgICByZXR1cm4gKCc8YXJ0aWNsZSBjbGFzcz0ic3gtaXRlbSIgc3R5bGU9ImRpc3BsYXk6YmxvY2siPjxoMiBzdHlsZT0ibWFyZ2luOjAgMCA0cHg7Zm9udC1zaXplOjE2cHgiPiVzPC9oMj4nCiAgICAgICAgICAgICAgICAnPHAgc3R5bGU9Im1hcmdpbjowIDAgNnB4O2ZvbnQtc2l6ZToxMy41cHgiPiVzIOKAlCDYp9mE2LnZhtmI2KfZhiDZiNin2YTZhdmI2KfYudmK2K8g2YjYp9mE2K7Yr9mF2KfYqiDZgdmKINi12YHYrdipINin2YTZhdi12KfZhNitINin2YTYrdmD2YjZhdmK2KkuPC9wPicKICAgICAgICAgICAgICAgICc8cCBzdHlsZT0ibWFyZ2luOjZweCAwIDAiPjxhIGhyZWY9IiVzIiBzdHlsZT0iY29sb3I6IzBmNWM0Mztmb250LXdlaWdodDo3MDA7dGV4dC1kZWNvcmF0aW9uOm5vbmU7Zm9udC1zaXplOjEzcHgiPtin2YHYqtitINi12YHYrdipINin2YTZhdi12KfZhNitINin2YTYrdmD2YjZhdmK2Kkg4oaQPC9hPjwvcD48L2FydGljbGU+JwogICAgICAgICAgICAgICAgKSAlIChlc2MobGFiZWwpLCBlc2Mobm90ZSksIEdPVikKICAgIG4gPSBsZW4obWF0Y2hlcykKICAgIGlmIG4gPT0gMDoKICAgICAgICByZXR1cm4gKCc8YXJ0aWNsZSBjbGFzcz0ic3gtaXRlbSIgc3R5bGU9ImRpc3BsYXk6YmxvY2siPjxoMiBzdHlsZT0ibWFyZ2luOjAgMCA0cHg7Zm9udC1zaXplOjE2cHgiPiVzPC9oMj4nCiAgICAgICAgICAgICAgICAnPHAgc3R5bGU9Im1hcmdpbjowO2ZvbnQtc2l6ZToxM3B4O2NvbG9yOiM4YTVhMDAiPtmF2YHZiti0INmG2LTYp9i3INmF2LPYrNmEINmE2LPZhyDZgdmKINin2YTYr9mE2YrZhCDZhNmE2K3Yp9is2Kkg2K/Zii4gJwogICAgICAgICAgICAgICAgJ9mE2Ygg2KrYudix2YEg2K3YryDZhdmI2KvZiNmC2Iwg2KfYqNi52KrZh9mI2YTZhtinINmI2YbYttmK2YHZhy48L3A+PC9hcnRpY2xlPicpICUgZXNjKGxhYmVsKQogICAgZXggPSBzb3J0ZWQobWF0Y2hlcywga2V5PWxhbWJkYSB4OiAtKDEgaWYgeC5nZXQoJ3AnKSBlbHNlIDApKVs6M10KICAgIGxpbmVzID0gW10KICAgIGZvciB4IGluIGV4OgogICAgICAgIHBoID0gKCcg4oCUIDxiPiVzPC9iPicgJSBlc2MoeFsncCddKSkgaWYgeC5nZXQoJ3AnKSBlbHNlICcnCiAgICAgICAgbGluZXMuYXBwZW5kKCc8YSBocmVmPSIvYi8lZC5odG1sIiBzdHlsZT0iY29sb3I6IzBmNWM0Mzt0ZXh0LWRlY29yYXRpb246bm9uZSI+JXM8L2E+JXMnICUgKHhbJ2lkJ10sIGVzYyh4WyduJ10pLCBwaCkpCiAgICBtb3JlID0gJycgaWYgbiA8PSAzIGVsc2UgJzxzcGFuIHN0eWxlPSJjb2xvcjojNWI2YjYzIj7ZiCVkINi62YrYsdmH2YU8L3NwYW4+JyAlIChuIC0gMykKICAgIHJldHVybiAoJzxhcnRpY2xlIGNsYXNzPSJzeC1pdGVtIiBzdHlsZT0iZGlzcGxheTpibG9jayI+PGgyIHN0eWxlPSJtYXJnaW46MCAwIDRweDtmb250LXNpemU6MTZweCI+JXM8L2gyPicKICAgICAgICAgICAgJzxwIHN0eWxlPSJtYXJnaW46MCAwIDZweDtmb250LXNpemU6MTIuNXB4O2NvbG9yOiM1YjZiNjMiPiVkINmB2Yog2KfZhNiv2YTZitmEJXM8L3A+JwogICAgICAgICAgICAnPGRpdiBzdHlsZT0iZm9udC1zaXplOjEzLjVweDtsaW5lLWhlaWdodDoxLjkiPiVzPC9kaXY+JwogICAgICAgICAgICAnPHAgc3R5bGU9Im1hcmdpbjo2cHggMCAwIj48YSBocmVmPSIlcyIgc3R5bGU9ImNvbG9yOiMwZjVjNDM7Zm9udC13ZWlnaHQ6NzAwO3RleHQtZGVjb3JhdGlvbjpub25lO2ZvbnQtc2l6ZToxM3B4Ij7YtNmI2YEg2KfZhNmD2YQg4oaQPC9hPjwvcD48L2FydGljbGU+JwogICAgICAgICAgICApICUgKGVzYyhsYWJlbCksIG4sICgnIMK3ICcgKyBlc2Mobm90ZSkpIGlmIG5vdGUgZWxzZSAnJywgJzxicj4nLmpvaW4obGluZXMpICsgKCcgJyArIG1vcmUgaWYgbW9yZSBlbHNlICcnKSwgcGFnZSkKCmJhc2UgPSBvcGVuKCdjL2J1aWxkaW5nLW1hdGVyaWFscy5odG1sJywgZW5jb2Rpbmc9J3V0Zi04JykucmVhZCgpCkJBTk5FUiA9ICgnPGRpdiBzdHlsZT0iYmFja2dyb3VuZDojZmZmM2NkO2JvcmRlcjoxcHggc29saWQgI2ZmZTA4YTtjb2xvcjojN2E1YjAwO3BhZGRpbmc6MTBweCAxMnB4OycKICAgICAgICAgICdib3JkZXItcmFkaXVzOjEwcHg7bWFyZ2luOjAgMCAxMnB4O2ZvbnQtd2VpZ2h0OjcwMCI+2YbYs9iu2Kkg2KrYrNix2YrYqNmK2Kkg2YTZhNmF2LHYp9is2LnYqSDigJQg2YXYtCDZhdmG2LTZiNix2Kkg2LnZhNmJINin2YTZhdmI2YLYuTwvZGl2PicpCnRpdGxlID0gJ9mF2K3Yqtin2Kwg2K3Yp9is2KnYnyDYp9iu2KrYp9ixINin2YTZhNmKINmF2K3Yqtin2KzZhyB8INiq2LTYqtin2YjZiicKZGVzYyA9ICfYp9io2K3YqyDYqNin2YTYrdin2KzYqSDZhdi0INio2KfZhNin2LPZhTog2KfYrtiq2KfYsSDYp9mE2YTZiiDZhdit2KrYp9is2Ycg2YXZhiDZiNix2YIg2K3Zg9mI2YXZitiMINiv2YPYqtmI2LHYjCDYqti52YTZitmF2Iwg2KrYtNi32YrYqNiMINij2YPZhNiMINi52LHYqNmK2KfYqiDZiNiu2K/Zhdin2KrYjCDZiNmG2LfZhNi52YTZgyDYp9mE2YTZiiDYqNmK2LnZhdmE2YfYpyDZgdmKINmF2LHZg9iyINij2KjZiNiq2LTYqi4nCnVybCA9ICdodHRwczovL3Rhc2h0YXd5LmdpdGh1Yi5pby9laGt0aXlhai5odG1sJwpzID0gYmFzZQpzID0gcmUuc3ViKHInPHRpdGxlPltePF0qPC90aXRsZT4nLCAnPHRpdGxlPiVzPC90aXRsZT4nICUgZXNjKHRpdGxlKSwgcywgY291bnQ9MSkKcyA9IHJlLnN1YihyJzxtZXRhIG5hbWU9ImRlc2NyaXB0aW9uIiBjb250ZW50PSJbXiJdKiI+JywgJzxtZXRhIG5hbWU9ImRlc2NyaXB0aW9uIiBjb250ZW50PSIlcyI+JyAlIGVzYyhkZXNjKSwgcywgY291bnQ9MSkKcyA9IHMucmVwbGFjZSgnPG1ldGEgbmFtZT0icm9ib3RzIiBjb250ZW50PSJpbmRleCxmb2xsb3csbWF4LWltYWdlLXByZXZpZXc6bGFyZ2UiPicsICc8bWV0YSBuYW1lPSJyb2JvdHMiIGNvbnRlbnQ9Im5vaW5kZXgsbm9mb2xsb3ciPicsIDEpCnMgPSByZS5zdWIocic8bWV0YSBwcm9wZXJ0eT0ib2c6dGl0bGUiIGNvbnRlbnQ9IlteIl0qIj4nLCAnPG1ldGEgcHJvcGVydHk9Im9nOnRpdGxlIiBjb250ZW50PSIlcyI+JyAlIGVzYyh0aXRsZSksIHMsIGNvdW50PTEpCnMgPSByZS5zdWIocic8bWV0YSBwcm9wZXJ0eT0ib2c6ZGVzY3JpcHRpb24iIGNvbnRlbnQ9IlteIl0qIj4nLCAnPG1ldGEgcHJvcGVydHk9Im9nOmRlc2NyaXB0aW9uIiBjb250ZW50PSIlcyI+JyAlIGVzYyhkZXNjKSwgcywgY291bnQ9MSkKcyA9IHJlLnN1YihyJzxtZXRhIHByb3BlcnR5PSJvZzp1cmwiIGNvbnRlbnQ9IlteIl0qIj4nLCAnPG1ldGEgcHJvcGVydHk9Im9nOnVybCIgY29udGVudD0iJXMiPicgJSBlc2ModXJsKSwgcywgY291bnQ9MSkKcyA9IHJlLnN1YihyJzxtZXRhIG5hbWU9InR3aXR0ZXI6dGl0bGUiIGNvbnRlbnQ9IlteIl0qIj4nLCAnPG1ldGEgbmFtZT0idHdpdHRlcjp0aXRsZSIgY29udGVudD0iJXMiPicgJSBlc2ModGl0bGUpLCBzLCBjb3VudD0xKQpzID0gcmUuc3ViKHInPGxpbmsgcmVsPSJjYW5vbmljYWwiIGhyZWY9IlteIl0qIj4nLCAnPGxpbmsgcmVsPSJjYW5vbmljYWwiIGhyZWY9IiVzIj4nICUgZXNjKHVybCksIHMsIGNvdW50PTEpCnMgPSBzLnJlcGxhY2UoJzxzdHJvbmc+2YXZiNin2K8g2KjZhtin2KEg2YjYudiv2K88L3N0cm9uZz4nLCAnPHN0cm9uZz7Zhdit2KrYp9isINit2KfYrNip2J88L3N0cm9uZz4nKQoKc2VjcyA9IFtdCnRvdGFsID0gMApmb3IgZ25hbWUsIG5lZWRzIGluIEdST1VQUzoKICAgIGNhcmRzID0gW10KICAgIGZvciBsYWJlbCwgbWF0Y2hlcywgcGFnZSwgbm90ZSBpbiBuZWVkczoKICAgICAgICB0b3RhbCArPSAxCiAgICAgICAgY2FyZHMuYXBwZW5kKGNhcmQobGFiZWwsIG1hdGNoZXMsIHBhZ2UsIG5vdGUpKQogICAgc2Vjcy5hcHBlbmQoJzxzZWN0aW9uIGNsYXNzPSJzeC1zZWMiPjxoMj4lczwvaDI+XG4lc1xuPC9zZWN0aW9uPicgJSAoZXNjKGduYW1lKSwgJ1xuJy5qb2luKGNhcmRzKSkpCgptYWluID0gKCc8bWFpbiBjbGFzcz0ic3gtY2FyZCI+XG4lczxoMT7Zhdit2KrYp9isINit2KfYrNip2J8g2KfYrtiq2KfYsSDYp9mE2YTZiiDZhdit2KrYp9is2Yc8L2gxPlxuJwogICAgICAgICc8cCBjbGFzcz0ic3gtc3ViIj4lZCDYrdin2KzYqSDCtyDZhdix2YPYsiDYo9io2YjYqti02KrYjCDZgtmG2Kc8L3A+XG4nCiAgICAgICAgJzxwIGNsYXNzPSJzeC1pbnRybyI+2YXYtCDZhNin2LLZhSDYqti52LHZgSDYp9iz2YUg2KfZhNmF2K3ZhC4g2KfYrtiq2KfYsSDYp9mE2K3Yp9is2Kkg2KfZhNmE2Yog2YXYrdiq2KfYrNmH2Kcg2YXZhiDYp9mE2YTZiiDYqtit2KrYjCDZiNmH2YbYt9mE2LnZhNmDINin2YTZhNmKINio2YrYudmF2YTZh9inINmB2Yog2YXYsdmD2LIg2KPYqNmI2KrYtNiqINio2KPYsdmC2KfZhdmH2YUuICcKICAgICAgICAn2YPZhCDYrdin2KzYqSDZhdix2KjZiNi32Kkg2KjYtdmB2K3YqSDYp9mE2YLYs9mFINin2YTZhNmKINmB2YrZh9inINin2YTYqtmB2KfYtdmK2YQuINmE2Ygg2KfZhNit2KfYrNipINmF2LQg2YXZiNis2YjYr9ip2Iwg2YXZg9iq2YjYqCDYpdmG2YfYpyDZhdi0INmF2YjYrNmI2K/YqSDigJQg2YXYtCDYqNmG2YTZgdmRINmI2YbYr9mI2LEuPC9wPlxuJwogICAgICAgICc8ZGl2IGNsYXNzPSJzeC1ub3RlIiBzdHlsZT0ibWFyZ2luOjAgMCAxMHB4Ij7Yp9mE2K3Yp9is2KfYqiDYp9mE2K3Zg9mI2YXZitipINmF2LHYqNmI2LfYqSDYqNi12YHYrdipIDxhIGhyZWY9IiVzIiBzdHlsZT0iY29sb3I6IzBmNWM0Mztmb250LXdlaWdodDo3MDAiPtin2YTZhdi12KfZhNitINin2YTYrdmD2YjZhdmK2Kk8L2E+2IwgJwogICAgICAgICfZiNin2YTZiNix2YIg2KfZhNmE2Yog2YXYrdiq2KfYrCDZhdmD2KrYqCDZitiu2YTZkdi12Ycg2YHZitmHIDxhIGhyZWY9Ii9iLzAuaHRtbCIgc3R5bGU9ImNvbG9yOiMwZjVjNDM7Zm9udC13ZWlnaHQ6NzAwIj7ZhdmD2KrYqCDYp9mE2KjYtdmF2Kkg2KfZhNix2KfYptiv2Kk8L2E+LjwvZGl2PlxuJwogICAgICAgICclc1xuPC9tYWluPicpICUgKEJBTk5FUiwgdG90YWwsIEdPViwgJ1xuJy5qb2luKHNlY3MpKQpzID0gcmUuc3ViKHInPG1haW4gY2xhc3M9InN4LWNhcmQiPi4qPzwvbWFpbj4nLCBtYWluLCBzLCBmbGFncz1yZS5TKQpvcGVuKCdwcmV2aWV3LW5lZWQuaHRtbCcsICd3JywgZW5jb2Rpbmc9J3V0Zi04Jykud3JpdGUocykKcHJpbnQoJ25lZWRzJywgdG90YWwsICdieXRlcycsIGxlbihzLmVuY29kZSgndXRmLTgnKSkpCnByaW50KCdlbXB0eSBuZWVkcycsIHN1bSgxIGZvciBnIGluIEdST1VQUyBmb3IgbiBpbiBnWzFdIGlmIGxlbihuWzFdKSA9PSAwKSkK"
HOURS_B64 = "IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KaW1wb3J0IGpzb24sIHJlLCBodG1sCmRlZiBlc2Mocyk6IHJldHVybiBodG1sLmVzY2FwZShzdHIocyksIHF1b3RlPVRydWUpCkQ9anNvbi5sb2FkKG9wZW4oJy90bXAvZGF0YS5qc29uJyxlbmNvZGluZz0ndXRmLTgnKSkKaXRlbXM9RFsnaXRlbXMnXQprbm93bj1beCBmb3IgeCBpbiBpdGVtcyBpZiAoeC5nZXQoJ2gnKSBvciAnJykuc3RyaXAoKSBhbmQgJ9i62YrYsSDZhdi52YTZhicgbm90IGluIHhbJ2gnXV0KdW5rbm93bj1beCBmb3IgeCBpbiBpdGVtcyBpZiB4IG5vdCBpbiBrbm93bl0KZnJvbSBjb2xsZWN0aW9ucyBpbXBvcnQgQ291bnRlciwgZGVmYXVsdGRpY3QKZ3JvdXBzPWRlZmF1bHRkaWN0KGxpc3QpCmZvciB4IGluIGtub3duOiBncm91cHNbeFsnYyddXS5hcHBlbmQoeCkKCmJhc2U9b3BlbignYy9idWlsZGluZy1tYXRlcmlhbHMuaHRtbCcsZW5jb2Rpbmc9J3V0Zi04JykucmVhZCgpCkJBTk5FUj0oJzxkaXYgc3R5bGU9ImJhY2tncm91bmQ6I2ZmZjNjZDtib3JkZXI6MXB4IHNvbGlkICNmZmUwOGE7Y29sb3I6IzdhNWIwMDtwYWRkaW5nOjEwcHggMTJweDsnCiAgICAgICAgJ2JvcmRlci1yYWRpdXM6MTBweDttYXJnaW46MCAwIDEycHg7Zm9udC13ZWlnaHQ6NzAwIj7Zhtiz2K7YqSDYqtis2LHZitio2YrYqSDZhNmE2YXYsdin2KzYudipIOKAlCDZhdi0INmF2YbYtNmI2LHYqSDYudmE2Ykg2KfZhNmF2YjZgti5PC9kaXY+JykKdGl0bGU9J9mF2YjYp9i52YrYryDYp9mE2LnZhdmEINin2YTZhdi52YTZhtipINmB2Yog2KPYqNmI2KrYtNiqIOKAlCAlZCDZhti02KfYtyB8INiq2LTYqtin2YjZiicgJSBsZW4oa25vd24pCmRlc2M9J9mF2YjYp9i52YrYryDYp9mE2LnZhdmEINin2YTZhdi52YTZhtipINmE2YAlZCDZhti02KfYtyDZgdmKINmF2LHZg9iyINij2KjZiNiq2LTYqtiMINio2YbYtSDYp9mE2YXYtdiv2LEg2LLZiiDZhdinINmH2YguICVkINmG2LTYp9i3INmF2YjYp9i52YrYr9mH2YUg2LrZitixINmF2LnZhNmG2Kkg2YjZhdmD2KrZiNioINil2YbZh9inINi62YrYsSDZhdi52YTZhtipLicgJSAobGVuKGtub3duKSwgbGVuKHVua25vd24pKQp1cmw9J2h0dHBzOi8vdGFzaHRhd3kuZ2l0aHViLmlvL21hd2FpZC5odG1sJwpzPWJhc2UKcz1yZS5zdWIocic8dGl0bGU+W148XSo8L3RpdGxlPicsJzx0aXRsZT4lczwvdGl0bGU+JyVlc2ModGl0bGUpLHMsY291bnQ9MSkKcz1yZS5zdWIocic8bWV0YSBuYW1lPSJkZXNjcmlwdGlvbiIgY29udGVudD0iW14iXSoiPicsJzxtZXRhIG5hbWU9ImRlc2NyaXB0aW9uIiBjb250ZW50PSIlcyI+JyVlc2MoZGVzYykscyxjb3VudD0xKQpzPXMucmVwbGFjZSgnPG1ldGEgbmFtZT0icm9ib3RzIiBjb250ZW50PSJpbmRleCxmb2xsb3csbWF4LWltYWdlLXByZXZpZXc6bGFyZ2UiPicsJzxtZXRhIG5hbWU9InJvYm90cyIgY29udGVudD0ibm9pbmRleCxub2ZvbGxvdyI+JywxKQpzPXJlLnN1YihyJzxtZXRhIHByb3BlcnR5PSJvZzp0aXRsZSIgY29udGVudD0iW14iXSoiPicsJzxtZXRhIHByb3BlcnR5PSJvZzp0aXRsZSIgY29udGVudD0iJXMiPiclZXNjKHRpdGxlKSxzLGNvdW50PTEpCnM9cmUuc3ViKHInPG1ldGEgcHJvcGVydHk9Im9nOmRlc2NyaXB0aW9uIiBjb250ZW50PSJbXiJdKiI+JywnPG1ldGEgcHJvcGVydHk9Im9nOmRlc2NyaXB0aW9uIiBjb250ZW50PSIlcyI+JyVlc2MoZGVzYykscyxjb3VudD0xKQpzPXJlLnN1YihyJzxtZXRhIHByb3BlcnR5PSJvZzp1cmwiIGNvbnRlbnQ9IlteIl0qIj4nLCc8bWV0YSBwcm9wZXJ0eT0ib2c6dXJsIiBjb250ZW50PSIlcyI+JyVlc2ModXJsKSxzLGNvdW50PTEpCnM9cmUuc3ViKHInPG1ldGEgbmFtZT0idHdpdHRlcjp0aXRsZSIgY29udGVudD0iW14iXSoiPicsJzxtZXRhIG5hbWU9InR3aXR0ZXI6dGl0bGUiIGNvbnRlbnQ9IiVzIj4nJWVzYyh0aXRsZSkscyxjb3VudD0xKQpzPXJlLnN1YihyJzxsaW5rIHJlbD0iY2Fub25pY2FsIiBocmVmPSJbXiJdKiI+JywnPGxpbmsgcmVsPSJjYW5vbmljYWwiIGhyZWY9IiVzIj4nJWVzYyh1cmwpLHMsY291bnQ9MSkKcz1zLnJlcGxhY2UoJzxzdHJvbmc+2YXZiNin2K8g2KjZhtin2KEg2YjYudiv2K88L3N0cm9uZz4nLCc8c3Ryb25nPtmF2YjYp9i52YrYryDYp9mE2LnZhdmEPC9zdHJvbmc+JykKCnNlY3M9W10KZm9yIGNhdCwgeHMgaW4gc29ydGVkKGdyb3Vwcy5pdGVtcygpLCBrZXk9bGFtYmRhIHQ6LWxlbih0WzFdKSk6CiAgICByb3dzPVtdCiAgICBmb3IgeCBpbiB4czoKICAgICAgICBzcmM9JycKICAgICAgICBpZiB4LmdldCgnc28nKTogc3JjPSc8YSBocmVmPSIlcyIgcmVsPSJub2ZvbGxvdyBub29wZW5lciIgdGFyZ2V0PSJfYmxhbmsiIHN0eWxlPSJjb2xvcjojMGY1YzQzIj4lczwvYT4nJShlc2MoeFsnc28nXSksZXNjKHguZ2V0KCdzbicpIG9yICfYp9mE2YXYtdiv2LEnKSkKICAgICAgICBlbGlmIHguZ2V0KCdzcmMnKTogc3JjPSc8YSBocmVmPSIlcyIgcmVsPSJub2ZvbGxvdyBub29wZW5lciIgdGFyZ2V0PSJfYmxhbmsiIHN0eWxlPSJjb2xvcjojMGY1YzQzIj4lczwvYT4nJShlc2MoeFsnc3JjJ10pLGVzYyh4LmdldCgnc24nKSBvciAn2KfZhNmF2LXYr9ixJykpCiAgICAgICAgcm93cy5hcHBlbmQoJzxhcnRpY2xlIGNsYXNzPSJzeC1pdGVtIiBzdHlsZT0iZGlzcGxheTpibG9jayI+PGgyIHN0eWxlPSJtYXJnaW46MCAwIDRweDtmb250LXNpemU6MTZweCI+JXM8L2gyPicKICAgICAgICAgICAgICAgICAgICAnPHAgc3R5bGU9Im1hcmdpbjowIDAgNHB4O2ZvbnQtc2l6ZToxMy41cHgiPiVzPC9wPicKICAgICAgICAgICAgICAgICAgICAnPHAgc3R5bGU9Im1hcmdpbjowO2ZvbnQtc2l6ZToxMnB4O2NvbG9yOiM1YjZiNjMiPiVzIMK3ICVzJXM8L3A+PC9hcnRpY2xlPicKICAgICAgICAgICAgICAgICAgICAlKGVzYyh4WyduJ10pLGVzYyh4WydoJ10pLGVzYyh4LmdldCgncycpIG9yICcnKSxlc2MoeC5nZXQoJ2FyJykgb3IgJycpLAogICAgICAgICAgICAgICAgICAgICAgKCcgwrcg2KfZhNmF2LXYr9ixOiAnK3NyYykgaWYgc3JjIGVsc2UgJycpKQogICAgc2Vjcy5hcHBlbmQoJzxzZWN0aW9uIGNsYXNzPSJzeC1zZWMiPjxoMj4lcyAoJWQpPC9oMj5cbiVzXG48L3NlY3Rpb24+JyUoZXNjKGNhdCksbGVuKHhzKSwnXG4nLmpvaW4ocm93cykpKQoKbWFpbj0oJzxtYWluIGNsYXNzPSJzeC1jYXJkIj5cbiVzPGgxPtmF2YjYp9i52YrYryDYp9mE2LnZhdmEINin2YTZhdi52YTZhtipINmB2Yog2KPYqNmI2KrYtNiqPC9oMT5cbicKICAgICAgJzxwIGNsYXNzPSJzeC1zdWIiPiVkINmG2LTYp9i3INio2YXZiNin2LnZitivINmF2LnZhNmG2KkgwrcgJWQg2YXZiNin2LnZitiv2YfZhSDYutmK2LEg2YXYudmE2YbYqTwvcD5cbicKICAgICAgJzxwIGNsYXNzPSJzeC1pbnRybyI+2K/ZiiDYp9mE2YXZiNin2LnZitivINin2YTZhNmKINmE2YLZitmG2KfZh9inINmF2YPYqtmI2KjYqSDZgdmKINmF2LXYr9ixINmF2LnZhNmG2Iwg2YjZg9mEINmI2KfYrdivINis2YbYqNmHINmG2LUg2KfZhNmF2LXYr9ixINiy2Yog2YXYpyDZh9mIIOKAlCDZhdmGINi62YrYsSDZhdinINmG2YTYrtmR2LXZhyDYo9mIINmG2LjYqNi32YcuICcKICAgICAgJ9in2YTYqNin2YLZiiAoJWQg2YbYtNin2Lcg2YXZhiAlZCkg2YXZiNin2LnZitiv2Ycg2YXYtCDZhdi52YTZhtipINmB2Yog2KPZiiDZhdi12K/YsdiMINmI2YXZg9iq2YjYqCDYudmE2YrZh9inIMKr2LrZitixINmF2LnZhNmGwrsg2YHZiiDYp9mE2K/ZhNmK2YTYjCDZiNmF2LQg2KjZhtiu2KrYsdi5INmF2YrYudin2K8uPC9wPlxuJwogICAgICAnPGRpdiBjbGFzcz0ic3gtbm90ZSIgc3R5bGU9Im1hcmdpbjowIDAgMTBweCI+2YTZiCDYtdin2K3YqCDZhti02KfYtyDYudin2YrYsiDZitir2KjZkdiqINmF2YjYp9i52YrYr9mH2Iwg2YrYqNi52KrZhNmG2Kcg2YjZhtmD2KrYqNmH2Kcg2KjYp9iz2YXZhyDZiNmF2LXYr9ix2YfYpy48L2Rpdj5cbicKICAgICAgJyVzXG48L21haW4+JyklKEJBTk5FUixsZW4oa25vd24pLGxlbih1bmtub3duKSxsZW4odW5rbm93biksbGVuKGl0ZW1zKSwnXG4nLmpvaW4oc2VjcykpCnM9cmUuc3ViKHInPG1haW4gY2xhc3M9InN4LWNhcmQiPi4qPzwvbWFpbj4nLG1haW4scyxmbGFncz1yZS5TKQpvcGVuKCdwcmV2aWV3LWhvdXJzLmh0bWwnLCd3JyxlbmNvZGluZz0ndXRmLTgnKS53cml0ZShzKQpwcmludCgna25vd24nLGxlbihrbm93biksJ3Vua25vd24nLGxlbih1bmtub3duKSwnYnl0ZXMnLGxlbihzLmVuY29kZSgndXRmLTgnKSkpCg=="
open('/tmp/gen_need_run.py','wb').write(base64.b64decode(NEED_B64))
open('/tmp/gen_hours_run.py','wb').write(base64.b64decode(HOURS_B64))
# -*- coding: utf-8 -*-
import json, re, os, html, sys
from collections import Counter, defaultdict
def esc(s): return html.escape(str(s), quote=True)

NEW = [
 dict(id=130, n='مركز الندى للعلاج الطبيعي والتغذية العلاجية', c='عيادات وأطباء', s='علاج طبيعي',
      a='أمام بنزينة التعاون، خلف صيدلية د. محمد كرم، بجوار عيادة د. نائل صلاح الدين',
      ar='مدينة أبوتشت', p='01055939094',
      h='يوميًا من ٩ ص إلى ٤ م، ما عدا الأحد والثلاثاء من ١:٣٠ ظهرًا إلى ٤ عصرًا',
      d='علاج طبيعي وتغذية علاجية وتأهيل بعد العمليات والإصابات الرياضية وإصابات الملاعب، بإشراف د. ندى محمود إدريس.',
      src='https://www.findhealthclinics.org/EG/Abu-Tisht/301613976378561/%D9%85%D8%B1%D9%83%D8%B2-%D8%A7%D9%84%D9%86%D8%AF%D9%89-%D9%84%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D8%A7%D9%84%D8%B7%D8%A8%D9%8A%D8%B9%D9%8A-%D9%88%D8%A7%D9%84%D8%AA%D8%BA%D8%B0%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC%D9%8A%D8%A9',
      sn='findhealthclinics.org (صفحة المركز)', so='', wa='201055939094', v='2026-12-27'),
 dict(id=131, n='مركز لايف ستايل للعلاج الطبيعي والتغذية العلاجية (Life Style center PT)', c='عيادات وأطباء', s='علاج طبيعي',
      a='أمام مستشفى أبوتشت العام، فوق عيادة د. محمود عنان، الدور التاني، بجوار معمل طيبة',
      ar='مدينة أبوتشت', p='01117063937',
      h='من ٩ ص إلى ٢ م، السبت للخميس (الجمعة مقفول)',
      d='علاج طبيعي وتغذية علاجية.',
      src='https://www.findhealthclinics.org/EG/Abu-Tisht/344374073094387/%D9%85%D8%B1%D9%83%D8%B2-%D9%84%D8%A7%D9%8A%D9%81-%D8%B3%D8%AA%D8%A7%D9%8A%D9%84-%D9%84%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D8%A7%D9%84%D8%B7%D8%A8%D9%8A%D8%B9%D9%8A-%D9%88%D8%A7%D9%84%D8%AA%D8%BA%D8%B0%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC%D9%8A%D8%A9Life-Style-center-PT',
      sn='findhealthclinics.org (صفحة المركز)', so='', wa='201117063937', v='2026-12-27'),
]

s=open('index.html',encoding='utf-8').read()
j=s.find('{', s.find('var DATA = '))
d=0;k=j;instr=None;es=False
while k<len(s):
    ch=s[k]
    if instr:
        if es: es=False
        elif ch=='\\': es=True
        elif ch==instr: instr=None
    else:
        if ch in '"\'': instr=ch
        elif ch=='{': d+=1
        elif ch=='}':
            d-=1
            if d==0: break
    k+=1
DATA=json.loads(s[j:k+1]); items=DATA['items']
have={x['id'] for x in items}
added=0
for n in NEW:
    if n['id'] not in have:
        items.append(n); added+=1
DATA['items']=items
s=s[:j]+json.dumps(DATA, ensure_ascii=False)+s[k+1:]
open('index.html','w',encoding='utf-8').write(s)
open('/tmp/data.json','w',encoding='utf-8').write(json.dumps(DATA, ensure_ascii=False))
print('added', added, 'total', len(items))

# ---------- counts (same rules as gen_counts) ----------
TOTAL=len(items); cc=Counter(x['c'] for x in items); ac=Counter(x.get('ar') or '' for x in items if (x.get('ar') or '').strip())
NCAT=len(cc); NAREA=len(ac); cat_order=[c for c,_ in cc.most_common()]; area_order=[a for a,_ in ac.most_common()]
AR=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')
def ar_num(n): return str(n).translate(AR)
s=open('index.html',encoding='utf-8').read()
s=re.sub(r'(دليل أبوتشت الإلكتروني: )[٠-٩0-9]+( نشاط وخدمة في )[٠-٩0-9]+( تصنيف)',
         lambda m: m.group(1)+ar_num(TOTAL)+m.group(2)+ar_num(NCAT)+m.group(3), s)
s=re.sub(r'<p class="file-fact">[^<]*</p>', '<p class="file-fact">%d نشاط · %d تصنيف · %d منطقة</p>'%(TOTAL,NCAT,NAREA), s, count=1)
s=re.sub(r'<p class="file-intro">دليل أنشطة وخدمات أبوتشت: \d+ نشاط في \d+ تصنيف',
         '<p class="file-intro">دليل أنشطة وخدمات أبوتشت: %d نشاط في %d تصنيف'%(TOTAL,NCAT), s, count=1)
chips='<div class="tw-chips" id="chips"><button type="button" class="tw-chip is-on" data-cat="">الكل (%d)</button>%s</div>'%(
    TOTAL, ''.join('<button type="button" class="tw-chip" data-cat="%s">%s (%d)</button>'%(esc(c),esc(c),cc[c]) for c in cat_order))
ci=s.find('<div class="tw-chips" id="chips">'); ce=s.find('</div>', ci)+6
s=s[:ci]+chips+s[ce:]
# nav links right after chips
if '/ehktiyaj.html' not in s:
    s=s[:ce]+'\n      <p class="sx-note" style="margin:6px 0 0">مش عارف تروح فين؟ <a href="/ehktiyaj.html" style="color:#0f5c43;font-weight:700">اختار الحاجة اللي محتاجها</a> · <a href="/mawaid.html" style="color:#0f5c43;font-weight:700">مواعيد العمل المعلنة</a></p>'+s[ce:]
si=s.find('<select class="tw-select" id="area"'); se=s.find('</select>', si)+9
head=s[si:s.find('>', si)+1]
s=s[:si]+head+'<option value="">كل المناطق</option>'+''.join('<option value="%s">%s (%d)</option>'%(a,a,ac[a]) for a in area_order)+'</select>'+s[se:]
i=s.find('<section class="sx-index"'); e=s.find('</section>', i)+10
sec=s[i:e]
catmap={n2.strip():h for h,n2 in re.findall(r'<li><a href="(/c/[a-z0-9-]+\.html)">([^<(]+) \(\d+\)</a></li>', sec)}
areamap={n2.strip():h for h,n2 in re.findall(r'<li><a href="(/a/[a-z0-9-]+\.html)">([^<(]+) \(\d+\)</a></li>', sec)}
bycat=defaultdict(list)
for x in items: bycat[x['c']].append(x)
parts=['<section class="sx-index" aria-label="فهرس الأنشطة">','<h2>فهرس الأنشطة والخدمات</h2>',
 '<p>كل الأنشطة المسجلة، مقسمة بالتصنيف والمنطقة، وكل نشاط له صفحة فيها عنوانه ورقمه ومصدره.</p>',
 '<h3>حسب التصنيف</h3><ul class="sx-chips">']
parts+=['<li><a href="%s">%s (%d)</a></li>'%(catmap[c],esc(c),cc[c]) for c in cat_order]
parts.append('</ul><h3>حسب المنطقة</h3><ul class="sx-chips">')
parts+=['<li><a href="%s">%s (%d)</a></li>'%(areamap[a],esc(a),ac[a]) for a in area_order]
parts.append('</ul><h3>كل الأنشطة (%d)</h3>'%TOTAL)
for c in cat_order:
    xs=sorted(bycat[c], key=lambda x:x['id'])
    parts.append('<details class="sx-details"><summary>%s (%d)</summary><ul>'%(esc(c),len(xs)))
    parts+=['<li><a href="/b/%d.html">%s</a> — <span style="color:#6b7d73">%s</span></li>'%(x['id'],esc(x['n']),esc(x.get('ar') or '')) for x in xs]
    parts.append('</ul></details>')
parts.append('</section>')
s=s[:i]+'\n'.join(parts)+s[e:]
open('index.html','w',encoding='utf-8').write(s)
print('counts regenerated: total',TOTAL,'cats',NCAT,'areas',NAREA)

# ---------- b pages ----------
TPL = open('b/112.html', encoding='utf-8').read()
def make_bpage(x, others):
    name, sub, area = x['n'], x['s'], x['ar']
    phone = x.get('p') or ''
    title = '%s — %s في أبوتشت | تشتاوي' % (name, sub)
    desc = '%s. %s. %s.' % (name, sub, ('الرقم ' + phone) if phone else 'الرقم غير معلن')
    url = 'https://tashtawy.github.io/b/%d.html' % x['id']
    t = TPL
    t = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % esc(title), t, count=1)
    t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), t, count=1)
    t = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, t, count=1)
    t = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(title), t, count=1)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, t, count=1)
    facts = [('التصنيف', '%s — %s' % (x['c'], sub)), ('المنطقة', area), ('العنوان', x.get('a') or 'غير معلن'),
             ('التليفون', phone or 'غير معلن'), ('المواعيد', x.get('h') or 'غير معلن')]
    facts_html = ''.join('<div><span>%s</span><b>%s</b></div>' % (esc(k), esc(v)) for k, v in facts)
    src_html = '<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (esc(x.get('src') or '#'), esc(x.get('sn') or 'المصدر'))
    map_html = 'https://www.google.com/maps/search/?api=1&query=' + esc((name + ' أبو تشت قنا').replace(' ', '+'))
    rel = ''.join('<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s</span>%s</a>' % (
        o['id'], esc(o['n']), esc(o['s']), ('<i>%s</i>' % esc(o['p'])) if o.get('p') else '<span style="color:#8a978f">الرقم غير معلن</span>')
        for o in others[:3])
    acts = ''
    if phone:
        acts += '<a class="sx-call" href="tel:%s">اتصل %s</a>' % (esc(phone), esc(phone))
    acts += '<a class="sx-map" href="%s" rel="nofollow noopener" target="_blank">افتح على خرائط جوجل</a><a href="/#/b/%d">افتح في الدليل</a>' % (map_html, x['id'])
    main = ('<main class="sx-card">\n'
            '<nav class="sx-crumbs" aria-label="مسار التصفح"><a href="/">الرئيسية</a> ‹ <a href="/c/clinics.html">%s</a></nav>\n'
            '<h1>%s</h1>\n<p class="sx-sub">%s · %s</p>\n'
            '<p class="sx-intro">%s</p>\n'
            '<div class="sx-acts">%s</div>\n'
            '<div class="facts">%s<div><span>المصدر</span><b>%s</b></div></div>\n'
            '<section class="sx-sec"><h2>أنشطة تانية في أبوتشت</h2>%s</section>\n'
            '</main>') % (esc(x['c']), esc(name), esc(sub), esc(area), esc(x.get('d') or desc),
                          acts, facts_html, src_html, rel)
    t = re.sub(r'<main class="sx-card">.*?</main>', main, t, flags=re.S)
    open('b/%d.html' % x['id'], 'w', encoding='utf-8').write(t)
    print('b page', x['id'])

clin = [x for x in items if x['c'] == 'عيادات وأطباء']
for n in NEW:
    others = [o for o in clin if o['id'] != n['id']]
    make_bpage(n, others)

# ---------- c/clinics.html ----------
c = 'c/clinics.html'
t = open(c, encoding='utf-8').read()
ncat = cc['عيادات وأطباء']
t = re.sub(r'<p class="sx-sub">\d+ نشاط مسجل', '<p class="sx-sub">%d نشاط مسجل' % ncat, t, count=1)
t = re.sub(r'— \d+ عيادات وأطباء بأرقامها', '— %d عيادات وأطباء بأرقامها' % ncat, t)
t = re.sub(r'"numberOfItems": \d+', '"numberOfItems": %d' % ncat, t, count=1)
rows = ''
for n in NEW:
    if '/b/%d.html' % n['id'] not in t:
        rows += ('<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s · %s</span>%s</a>\n'
                 % (n['id'], esc(n['n']), esc(n['s']), esc(n['ar']),
                    ('<i>%s</i>' % esc(n['p'])) if n.get('p') else '<span style="color:#8a978f">الرقم غير معلن</span>'))
if rows:
    i = t.find('<section class="sx-sec"><h2>القائمة</h2>')
    e = t.find('</section>', i)
    t = t[:e] + rows + t[e:]
# area list count for مدينة أبوتشت
t = re.sub(r'(/a/abu-tesht\.html">مدينة أبوتشت</a> <em>\()(\d+)(\))', lambda m: m.group(1) + str(ac['مدينة أبوتشت']) + m.group(3), t)
# JSON-LD list items
def add_ld(t):
    m = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "CollectionPage".*?)</script>', t, re.S)
    if not m: return t
    obj = json.loads(m.group(1))
    els = obj.get('mainEntity', {}).get('itemListElement', [])
    have = {e.get('url') for e in els}
    for n in NEW:
        u = 'https://tashtawy.github.io/b/%d.html' % n['id']
        if u not in have:
            els.append({'@type': 'ListItem', 'position': len(els) + 1, 'url': u, 'name': n['n']})
    for i2, e in enumerate(els, 1): e['position'] = i2
    obj.setdefault('mainEntity', {})['itemListElement'] = els
    obj['mainEntity']['numberOfItems'] = len(els)
    return t[:m.start(1)] + json.dumps(obj, ensure_ascii=False, separators=(', ', ': ')) + t[m.end(1):]
t = add_ld(t)
open(c, 'w', encoding='utf-8').write(t)
print('clinics rows added:', bool(rows), 'count', ncat)

# ---------- live pages from the preview generators ----------
import subprocess
subprocess.run([sys.executable, '/tmp/gen_need_run.py'], check=True, cwd='.')
subprocess.run([sys.executable, '/tmp/gen_hours_run.py'], check=True, cwd='.')
for src, dst in (('preview-need.html', 'ehktiyaj.html'), ('preview-hours.html', 'mawaid.html')):
    t = open(src, encoding='utf-8').read()
    t = t.replace('<meta name="robots" content="noindex,nofollow">', '<meta name="robots" content="index,follow,max-image-preview:large">')
    t = re.sub(r'<div style="background:#fff3cd;[^"]*">نسخة تجريبية للمراجعة — مش منشورة على الموقع</div>\s*', '', t)
    open(dst, 'w', encoding='utf-8').write(t)
    os.remove(src)
    print('live page', dst, len(t.encode('utf-8')))

# ---------- sitemap ----------
sm = open('sitemap.xml', encoding='utf-8').read()
add = ''
for u in ['ehktiyaj.html', 'mawaid.html']:
    if u not in sm:
        add += '  <url><loc>https://tashtawy.github.io/%s</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>\n' % u
for n in NEW:
    if '/b/%d.html' % n['id'] not in sm:
        add += '  <url><loc>https://tashtawy.github.io/b/%d.html</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.7</priority></url>\n' % n['id']
if add:
    sm = sm.replace('</urlset>', add + '</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print('sitemap locs', sm.count('<loc>'))

# ---------- assertions ----------
errs = []
t = open('index.html', encoding='utf-8').read()
m = re.search(r'data-cat="">الكل \((\d+)\)<', t)
if not m or int(m.group(1)) != TOTAL: errs.append('chip total')
i = t.find('<section class="sx-index"'); e = t.find('</section>', i) + 10
ids = re.findall(r'href="/b/(\d+)\.html"', t[i:e])
if len(set(ids)) != TOTAL: errs.append('index ids %d != %d' % (len(set(ids)), TOTAL))
if set(int(x) for x in ids) != {x['id'] for x in items}: errs.append('index ids != DATA')
for c2, n2 in re.findall(r'class="tw-chip[^"]*" data-cat="([^"]*)">[^<]*\((\d+)\)<', t):
    if c2 and int(n2) != cc.get(c2, 0): errs.append('chip %s' % c2)
sm2 = open('sitemap.xml', encoding='utf-8').read()
bids = {int(x) for x in re.findall(r'/b/(\d+)\.html', sm2)}
missing = {x['id'] for x in items} - bids
if missing: errs.append('sitemap missing %s' % sorted(missing))
for n in NEW:
    p = 'b/%d.html' % n['id']
    if not os.path.exists(p): errs.append('missing %s' % p)
for p in ('ehktiyaj.html', 'mawaid.html'):
    if not os.path.exists(p): errs.append('missing %s' % p)
    if 'noindex' in open(p, encoding='utf-8').read(): errs.append('%s still noindex' % p)
if errs:
    print('BUILD FAILED:'); [print(' -', x) for x in errs]; sys.exit(1)
print('ALL OK: total', TOTAL, 'items; pages ehktiyaj/mawaid; sitemap', sm2.count('<loc>'))
