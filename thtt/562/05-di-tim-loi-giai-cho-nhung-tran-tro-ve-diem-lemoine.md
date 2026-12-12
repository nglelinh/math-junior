---
layout: thtt_article
title: "Đi tìm lời giải cho những trăn trở về điểm Lemoine"
slug: "05-di-tim-loi-giai-cho-nhung-tran-tro-ve-diem-lemoine"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Viết Chương (Cựu học sinh THPT chuyên Hà Tĩnh)"
issue: 562
month: 4
year: 2024
magazine_pages: "17–19"
pages: "17–19"
lang: vi
permalink: /thtt/562/05-di-tim-loi-giai-cho-nhung-tran-tro-ve-diem-lemoine/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Xuất phát từ câu hỏi mở trên Tạp chí Toán học và Tuổi trẻ số 375 về mối quan hệ định lượng giữa trọng tâm $G$ và điểm Lemoine $L$ trong tam giác $ABC$, bài viết này thiết lập các công thức tính khoảng cách từ điểm Lemoine $L$ đến bốn điểm đặc biệt quen thuộc của tam giác: trọng tâm $G$, tâm đường tròn nội tiếp $I$, trực tâm $H$ và tâm đường tròn ngoại tiếp $O$.

## 1. Tính $LA, LB, LC$ và khoảng cách $LG$

Ta sử dụng hệ thức Leibniz với trọng tâm $G$ của $\triangle ABC$ (độ dài ba cạnh $BC = a, CA = b, AB = c$):
$$MA^2 + MB^2 + MC^2 = GA^2 + GB^2 + GC^2 + 3MG^2, \qquad GA^2 + GB^2 + GC^2 = \frac{1}{3}(a^2 + b^2 + c^2).$$

Cho $M \equiv L$, để tính $LG$ ta cần tính $LA^2, LB^2, LC^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-05-1.svg' | relative_url }}" alt="Điểm Lemoine L và các đường đối trung AX, BY, CZ">
</figure>

Gọi $X, Y, Z$ lần lượt là giao điểm của $AL, BL, CL$ với $BC, CA, AB$. Theo tính chất đường đối trung:
$$\frac{XB}{XC} = \frac{c^2}{b^2} \Rightarrow \frac{XB}{BC} = \frac{c^2}{b^2 + c^2}, \qquad \frac{ZA}{ZB} = \frac{b^2}{a^2}, \qquad \frac{YC}{YA} = \frac{a^2}{c^2}.$$

Áp dụng định lý Van Aubel cho điểm đồng quy $L$:
$$\frac{LA}{LX} = \frac{ZA}{ZB} + \frac{YA}{YC} = \frac{b^2 + c^2}{a^2} \Rightarrow \frac{LA}{AX} = \frac{b^2 + c^2}{a^2 + b^2 + c^2}.$$

Tính $AX^2$ theo định lý côsin trong $\triangle ABX$, rồi nhân với $\left(\dfrac{b^2 + c^2}{a^2 + b^2 + c^2}\right)^2$, ta thu được:
$$LA^2 = \frac{2b^4c^2 + 2b^2c^4 - a^2b^2c^2}{(a^2 + b^2 + c^2)^2}.$$

Tương tự cho $LB^2, LC^2$, thay vào hệ thức Leibniz suy ra:
$$LG = \frac{1}{3(a^2 + b^2 + c^2)}\sqrt{3(a^4b^2 + a^2b^4 + b^4c^2 + b^2c^4 + c^4a^2 + c^2a^4) - a^6 - b^6 - c^6 - 15a^2b^2c^2}.$$

## 2. Tính khoảng cách $LI$

Với mọi điểm $M$ nằm trong $\triangle ABC$, đặt $S_a = S_{MBC}, S_b = S_{MCA}, S_c = S_{MAB}$, ta có đẳng thức vectơ tâm tỉ cự:
$$S_a \overrightarrow{MA} + S_b \overrightarrow{MB} + S_c \overrightarrow{MC} = \vec{0}. \quad (1)$$

Cho $M \equiv I$ (tâm nội tiếp) và chia hai vế cho nửa bán kính nội tiếp $\dfrac{r}{2}$ được $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$, dẫn tới:
$$aLA^2 + bLB^2 + cLC^2 = (a + b + c)LI^2 + aIA^2 + bIB^2 + cIC^2.$$

Sử dụng đẳng thức $aIA^2 + bIB^2 + cIC^2 = abc$ và thay $LA^2, LB^2, LC^2$ vào rồi rút gọn:
$$LI = \frac{1}{a^2 + b^2 + c^2}\sqrt{\frac{abc}{a + b + c}\left(2\sum_{\text{sym} } a^3b - \sum a^4 - 2\sum a^2b^2 - abc(a + b + c)\right)}.$$

## 3. Tính khoảng cách $LH$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-05-2.svg' | relative_url }}" alt="Trực tâm H trong tam giác nhọn ABC">
</figure>

Xét $\triangle ABC$ nhọn có diện tích $S$, trực tâm $H$ và $S_a = S_{HBC}, S_b = S_{HAC}, S_c = S_{HAB}$. Tương tự ta có:
$$\frac{S_a}{S}LA^2 + \frac{S_b}{S}LB^2 + \frac{S_c}{S}LC^2 = LH^2 + \frac{S_a}{S}HA^2 + \frac{S_b}{S}HB^2 + \frac{S_c}{S}HC^2.$$

Do $\triangle ABC$ và $\triangle HBC$ cùng bán kính ngoại tiếp $R$:
$$\frac{S_a}{S} = \frac{HB \cdot HC}{bc} = \frac{4R^2\cos B\cos C}{bc} = \frac{(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)}{16S^2}, \qquad HA^2 = \frac{a^2(b^2 + c^2 - a^2)^2}{16S^2}.$$

Thay vào công thức và dùng $\dfrac{\sum a^2(b^2 + c^2 - a^2)}{16S^2} = 1$, rút gọn thu được:
$$LH = \frac{1}{4S(a^2 + b^2 + c^2)}\sqrt{a^{10} + b^{10} + c^{10} + a^6b^2c^2 + a^2b^6c^2 + a^2b^2c^6 - a^8b^2 - a^8c^2 - b^8c^2 - b^8a^2 - c^8a^2 - c^8b^2}.$$

## 4. Tính khoảng cách $LO$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-05-3.svg' | relative_url }}" alt="Tâm đường tròn ngoại tiếp O trong tam giác nhọn ABC">
</figure>

Xét $M \equiv O$ với $S_a = S_{OBC} = \dfrac{a^2(b^2 + c^2 - a^2)}{16S}$, suy ra $\dfrac{S_a}{S} = \dfrac{a^2(b^2 + c^2 - a^2)}{16S^2}$. Kết hợp $OA^2 = OB^2 = OC^2 = R^2 = \dfrac{a^2b^2c^2}{16S^2}$ vào đẳng thức tâm tỉ cự:
$$LO^2 = \frac{S_a}{S}(LA^2 - R^2) + \frac{S_b}{S}(LB^2 - R^2) + \frac{S_c}{S}(LC^2 - R^2).$$

Rút gọn biểu thức ta nhận được công thức rất đẹp:
$$LO = \frac{abc}{2S(a^2 + b^2 + c^2)}\sqrt{a^4 + b^4 + c^4 - a^2b^2 - b^2c^2 - c^2a^2}.$$

Còn nhiều điểm đặc biệt khác trong tam giác như điểm Gergonne, Nagel, Mittenpunkt, Spieker, Fermat, Schiffler... Việc tính khoảng cách từ điểm Lemoine tới các điểm này xin dành cho bạn đọc tiếp tục khám phá!
