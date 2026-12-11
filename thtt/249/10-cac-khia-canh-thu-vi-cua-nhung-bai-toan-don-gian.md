---
layout: thtt_article
title: "Các khía cạnh thú vị của những bài toán đơn giản"
slug: "10-cac-khia-canh-thu-vi-cua-nhung-bai-toan-don-gian"
section: "Học sinh tìm tòi"
author: "Lưu Minh Đức (Lớp 12 PTNK, ĐHQG Tp Hồ Chí Minh)"
issue: 249
month: "03"
year: 1998
magazine_pages: "18–19"
pages: "18–19"
lang: vi
permalink: /thtt/249/10-cac-khia-canh-thu-vi-cua-nhung-bai-toan-don-gian/
---

*Các bạn thân mến, chắc các bạn đã biết có những định lí đẹp trong toán học lại bắt nguồn từ những bài toán khá đơn giản. Do đó, trong quá trình học toán nếu chúng ta biết lật đi lật lại những bài toán đó thì có thể thu được rất nhiều điều mới mẻ và bổ ích. Sau đây tôi xin trình bày một số kết quả khá thú vị mà tôi đã tìm được trong quá trình giải toán.*

Bài toán sau đây rất quen thuộc với chúng ta: *"Cho $A, B, C$ là 3 góc của một tam giác. Chứng minh rằng:*
$$\sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}. \qquad (1)\text{"}$$

**Chứng minh.** Ta chứng minh kết luận mạnh hơn:
$$\sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4}.$$
Thật vậy, ta có:
$$\begin{aligned}
\frac{9}{4} - (\sin^2 A + \sin^2 B + \sin^2 C) &= \left(\frac{1}{2} - \sin^2 A\right) + \left(\frac{1}{2} - \sin^2 B\right) + (1 - \sin^2 C) + \frac{1}{4} \\
&= \frac{\cos 2A}{2} + \frac{\cos 2B}{2} + \cos^2 C + \frac{1}{4} \\
&= \cos(A + B)\cos(A - B) + \cos^2 C + \frac{1}{4} \\
&= \cos^2 C - \cos C \cos(A - B) + \frac{1}{4} \\
&= \left(\cos C - \frac{1}{2}\cos(A - B)\right)^2 + \left(\frac{1}{4} - \frac{1}{4}\cos^2(A - B)\right) \ge 0.
\end{aligned}$$

Sau khi giải bài toán này tôi nghĩ: mình thử biểu diễn $\sin A, \sin B, \sin C$ qua các đại lượng khác trong tam giác để xem sẽ thu được gì? Cụ thể là:
$$\sin A = \frac{2S}{bc},\qquad \sin B = \frac{2S}{ac},\qquad \sin C = \frac{2S}{ab}$$
(với $S, a, b, c$ lần lượt là diện tích và độ dài 3 cạnh của tam giác), và ta được:
$$(1) \Leftrightarrow 2S\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) \le \frac{3\sqrt{3}}{2}$$
$$\Leftrightarrow 2S\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right)(ab + bc + ca) \le \frac{3\sqrt{3}}{2}(ab + bc + ca). \qquad (2)$$
Áp dụng bất đẳng thức Bunhiacốpxki ta được:
$$(ab + bc + ca)\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) \ge 9. \qquad (3)$$
Từ (2), (3) ta suy ra:
$$\frac{3\sqrt{3}}{2}(ab + bc + ca) \ge 18S \Rightarrow ab + bc + ca \ge 4S\sqrt{3}.$$

Kết quả ta thu được chính là trường hợp mạnh hơn của bài toán: *"Nếu $a, b, c$ là 3 cạnh của một tam giác và $S$ là diện tích của tam giác đó thì $a^2 + b^2 + c^2 \ge 4S\sqrt{3}$"*. Bài toán này được đề cập trong khá nhiều tài liệu.

Bằng cách tương tự, từ những bất đẳng thức lượng giác khác trong tam giác bạn có thể tìm được các bất đẳng thức giữa các cạnh, giữa cạnh và diện tích. Chẳng hạn từ:
$$\cos A + \cos B + \cos C \le \frac{3}{2}$$
bạn sẽ thu được bất đẳng thức:
$$a(b^2 + c^2 - a^2) + b(c^2 + a^2 - b^2) + c(a^2 + b^2 - c^2) \le 3abc.$$

Có lần tôi gặp phải bài toán: *"Cho tam giác nhọn $ABC$. Gọi $H, O$ lần lượt là trực tâm và tâm đường tròn ngoại tiếp của tam giác. Chứng minh rằng $\widehat{HAO} = |B - C|$"*.

Lời giải của bài toán trên khá đơn giản, nhưng tôi nhận thấy $B - C$ là một góc đặc biệt nên thử áp dụng định lí hàm số cosin cho tam giác $HAO$ thì tôi được:
$$\cos(B - C) = \cos(|B - C|) = \cos\widehat{HAO} = \frac{HA^2 + OA^2 - OH^2}{2HA \cdot OA}$$
$$\Leftrightarrow \cos(B - C) = \frac{HA^2 + R^2 - OH^2}{2R \cdot HA} \Leftrightarrow AH\cos(B - C) = \frac{HA^2 + R^2 - OH^2}{2R}.$$
Tương tự:
$$BH\cos(C - A) = \frac{HB^2 + R^2 - OH^2}{2R},$$
$$CH\cos(A - B) = \frac{HC^2 + R^2 - OH^2}{2R}.$$
Cộng các đẳng thức trên vế với vế, ta được:
$$AH\cos(B - C) + BH\cos(C - A) + CH\cos(A - B) = \frac{HA^2 + HB^2 + HC^2 + 3R^2 - 3OH^2}{2R}. \qquad (*)$$

Nhận xét rằng $HG \ge OG$ nên $HA^2 + HB^2 + HC^2 \ge OA^2 + OB^2 + OC^2 = 3R^2$ và hơn nữa $OH^2 = 9R^2 - (a^2 + b^2 + c^2)$. Kết hợp với $(*)$ ta thu được:
$$\frac{HA^2 + HB^2 + HC^2 + 3R^2 - 3OH^2}{2R} \ge \frac{3R^2 + 3R^2 - 3\big(9R^2 - (a^2 + b^2 + c^2)\big)}{2R} = \frac{3(a^2 + b^2 + c^2) - 21R^2}{2R}$$
$$\Rightarrow AH\cos(B - C) + BH\cos(C - A) + CH\cos(A - B) \ge \frac{3(a^2 + b^2 + c^2) - 21R^2}{2R}.$$

Vậy ta đã có bài toán: *"Cho tam giác nhọn $ABC$. Gọi $R$ là bán kính đường tròn ngoại tiếp, $H$ là trực tâm của tam giác. Chứng minh rằng:*
$$AH\cos(B - C) + BH\cos(C - A) + CH\cos(A - B) \ge \frac{3(a^2 + b^2 + c^2) - 21R^2}{2R}.$$
*Dấu "bằng" xảy ra khi và chỉ khi tam giác $ABC$ đều."*

Nếu tam giác $ABC$ tù thì kết quả sẽ ra sao? Và với những điểm đặc biệt khác trong tam giác thì ta sẽ thu được những hệ thức gì? Câu trả lời thuộc về các bạn, dưới đây là hai kết quả mà tôi đã tìm được:

Cho tam giác $ABC$. Gọi $I$ là tâm đường tròn nội tiếp tam giác *(bản in gốc ghi nhầm là "ngoại tiếp")*, $S$ là diện tích tam giác. Ta có:
$$a \cdot IA \cdot \cos\left(\frac{B - C}{2}\right) + b \cdot IB \cdot \cos\left(\frac{C - A}{2}\right) + c \cdot IC \cdot \cos\left(\frac{A - B}{2}\right) = 4S,$$
$$IA \cdot \cos\left(\frac{B - C}{2}\right) + IB \cdot \cos\left(\frac{C - A}{2}\right) + IC \cdot \cos\left(\frac{A - B}{2}\right) \ge \frac{18Rr + a^2 + b^2 + c^2}{6R}$$
($R, r$ là bán kính đường tròn ngoại tiếp và nội tiếp tam giác).

Chúc các bạn tìm được nhiều bài toán đẹp hơn!

*(Trích từ tập san "Chuyên đề toán học" số 2 của học sinh trường Phổ thông năng khiếu Đại học Quốc gia Tp Hồ Chí Minh).*
