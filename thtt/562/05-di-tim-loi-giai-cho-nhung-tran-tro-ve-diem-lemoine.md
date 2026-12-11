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
lang: vi
permalink: /thtt/562/05-di-tim-loi-giai-cho-nhung-tran-tro-ve-diem-lemoine/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-bandoctimtoi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Đã bao giờ các bạn trăn trở với những câu hỏi mở trên Tạp chí Toán học và Tuổi trẻ? Nhưng với tôi thì có. Cách đây hơn 15 năm, trong số 375, chuyên mục *Bạn đọc tìm tòi* đã có những nghiên cứu về mối tương quan vị trí hình học giữa trọng tâm $G$ và điểm Lemoine (mà ta ký hiệu là $L$) trong tam giác $ABC$. Ở cuối bài, tác giả có một mong mỏi hết sức mới mẻ: *"Giá như có được một hệ thức định lượng hoặc một bất đẳng thức nào đó giữa chúng thì tuyệt biết bao!"*. Mong mỏi đó làm tôi rất ấn tượng và cứ trăn trở mãi.

Suốt 15 năm qua, tôi đã nhiều lần cố gắng đi tìm câu trả lời, nhưng không thành công. Hôm nay tôi đã mở từng trang cuốn sách *"Bài tập nâng cao và một số chuyên đề hình học 10"* — tác giả TS. Nguyễn Minh Hà $(*)$ như muốn tìm ra một manh mối nào đó. Và thật may mắn, tôi bắt gặp ví dụ 5.6 (trang 65), phát biểu như sau:

*Cho tam giác $ABC$, trọng tâm $G$. Chứng minh rằng với mọi điểm $M$, ta có:*
$$MA^2 + MB^2 + MC^2 = GA^2 + GB^2 + GC^2 + 3MG^2.$$

**Lời giải.** Ta có:
$$\begin{aligned}
MA^2 + MB^2 + MC^2 &= \left(\overrightarrow{MG} + \overrightarrow{GA}\right)^2 + \left(\overrightarrow{MG} + \overrightarrow{GB}\right)^2 + \left(\overrightarrow{MG} + \overrightarrow{GC}\right)^2 \\
&= 3MG^2 + 2\overrightarrow{MG}\left(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC}\right) + GA^2 + GB^2 + GC^2 \\
&= 3MG^2 + GA^2 + GB^2 + GC^2 \quad \text{(đpcm)}.
\end{aligned}$$

Và nếu như ta cho $M$ trùng với $L$, ta có:
$$LA^2 + LB^2 + LC^2 = 3LG^2 + GA^2 + GB^2 + GC^2.$$

Để ý rằng $GA^2 + GB^2 + GC^2 = \dfrac{1}{3}(a^2 + b^2 + c^2)$ (với $a = BC,\; b = CA,\; c = AB$) (hệ thức Leibniz), vậy là để tính $LG$, ta chỉ cần tính được $LA, LB, LC$. Nhưng tính như thế nào đây, không hề đơn giản chút nào!

Tôi đã dành nhiều thời gian để lật lại hàng trăm tờ Tạp chí TH&TT trước đây, và trong số 451 đã tìm thấy **Định lí Van-Aubel**, nội dung như sau:

*Nếu trên các cạnh $BC, CA, AB$ của tam giác $ABC$ lấy các điểm $X, Y, Z$ tương ứng sao cho $AX, BY, CZ$ đồng quy tại $J$ thì ta có hệ thức:*
$$\frac{JA}{JX} = \frac{ZA}{ZB} + \frac{YA}{YC}.$$
(Bạn đọc xem phép chứng minh trên TH&TT số 451, tháng 1 năm 2015, trang 2).

Tới đây, ta quay trở lại bài viết ở số 375 để xem mô tả về đường đối trung: *"Đường đối trung là tập hợp những điểm thuộc miền tam giác $ABC$ sao cho khoảng cách từ điểm đó đến hai cạnh $AB$ và $AC$ tỉ lệ thuận với độ dài $AB$ và $AC$"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-05-lemoine.svg' | relative_url }}" alt="Tam giác ABC với ba đường đối trung AX, BY, CZ đồng quy tại điểm Lemoine L">
</figure>

Tức là $\dfrac{AB}{AC} = \dfrac{d(X; AB)}{d(X; AC)} = \dfrac{XB \cdot \sin B}{XC \cdot \sin C}$. Suy ra:
$$\frac{XB}{XC} = \frac{AB \cdot \sin C}{AC \cdot \sin B} = \frac{AB^2}{AC^2} = \frac{c^2}{b^2},$$
do đó $\dfrac{XB}{BC} = \dfrac{c^2}{b^2 + c^2}$. Tương tự cũng có:
$$\frac{ZA}{ZB} = \frac{b^2}{a^2}; \quad \frac{YC}{YA} = \frac{a^2}{c^2}.$$

Từ đó áp dụng định lý Van-Aubel ta có:
$$\frac{LA}{LX} = \frac{ZA}{ZB} + \frac{YA}{YC} = \frac{b^2 + c^2}{a^2}.$$
Suy ra $\dfrac{LA}{AX} = \dfrac{b^2 + c^2}{a^2 + b^2 + c^2}$. Mà theo định lý côsin trong tam giác $ABX$ ta có:
$$\begin{aligned}
AX^2 &= AB^2 + BX^2 - 2AB \cdot BX \cdot \cos B \\
&= c^2 + \left(a \cdot \frac{c^2}{b^2 + c^2}\right)^2 - 2c \left(a \cdot \frac{c^2}{b^2 + c^2}\right) \cdot \frac{c^2 + a^2 - b^2}{2ca} \\
&= c^2 + \left(a \cdot \frac{c^2}{b^2 + c^2}\right)^2 - \left(\frac{c^2}{b^2 + c^2}\right)(c^2 + a^2 - b^2).
\end{aligned}$$
Suy ra:
$$\begin{aligned}
LA^2 &= AX^2 \cdot \left(\frac{b^2 + c^2}{a^2 + b^2 + c^2}\right)^2 \\
&= \frac{1}{(a^2 + b^2 + c^2)^2}\left[(b^2 + c^2)^2 c^2 + a^2 c^4 - (b^2 + c^2)c^2(c^2 + a^2 - b^2)\right] \\
&= \frac{1}{(a^2 + b^2 + c^2)^2}\left(2b^4c^2 + 2b^2c^4 - a^2b^2c^2\right).
\end{aligned}$$

Tính toán tương tự cho $LB^2$ và $LC^2$, từ đó ta rút ra được:
$$LG = \frac{1}{3(a^2 + b^2 + c^2)}\sqrt{3(a^4b^2 + a^2b^4 + b^4c^2 + b^2c^4 + c^4a^2 + c^2a^4) - a^6 - b^6 - c^6 - 15a^2b^2c^2}.$$

Chưa chịu dừng lại ở đó, tôi tự hỏi rằng khoảng cách từ điểm Lemoine tới tâm đường tròn nội tiếp $I$, trực tâm $H$, tâm đường tròn ngoại tiếp $O$ của tam giác $ABC$ liệu có tính được hay không? Tôi tiếp tục tìm kiếm manh mối trong tài liệu $(*)$, và may mắn khi gặp ví dụ 1.21 (trang 19), phát biểu như sau:

*Cho tam giác $ABC$ và một điểm $M$ bất kỳ trong tam giác. Đặt $S_{MBC} = S_a,\; S_{MCA} = S_b,\; S_{MAB} = S_c$. Chứng minh rằng:*
$$S_a \overrightarrow{MA} + S_b \overrightarrow{MB} + S_c \overrightarrow{MC} = \vec{0} \quad (1).$$
*(Nếu $M$ nằm ngoài tam giác $ABC$, chẳng hạn $M$ thuộc góc $\widehat{BAC}$, tương tự ta cũng có kết quả: $-S_a \overrightarrow{MA} + S_b \overrightarrow{MB} + S_c \overrightarrow{MC} = \vec{0}$).*

### Tính $LI$

Cho $M$ trùng với $I$ và chia $2$ vế của $(1)$ cho nửa bán kính đường tròn nội tiếp, ta có:
$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}.$$
Từ đó làm tương tự lời giải ví dụ 5.6 ở trên, ta có:
$$aLA^2 + bLB^2 + cLC^2 = (a + b + c)LI^2 + aIA^2 + bIB^2 + cIC^2 \quad (2).$$
Trong đó, để ý rằng $aIA^2 + bIB^2 + cIC^2 = abc$ (xem ví dụ 5.10, trang 67, tài liệu $(*)$), và áp dụng công thức $LA^2, LB^2, LC^2$, rồi thay vào $(2)$ ta có:
$$(a + b + c)LI^2 = \frac{\sum a(2b^4c^2 + 2b^2c^4 - a^2b^2c^2)}{(a^2 + b^2 + c^2)^2} - abc.$$
Từ đây rút gọn ra được:
$$LI = \frac{1}{a^2 + b^2 + c^2}\sqrt{\frac{abc}{a + b + c}}\sqrt{2a^3b + 2a^3c + 2b^3c + 2b^3a + 2c^3a + 2c^3b - a^4 - b^4 - c^4 - 2a^2b^2 - 2b^2c^2 - 2c^2a^2 - a^2bc - b^2ca - c^2ab}.$$

### Tính $LH$

Xét trường hợp tam giác $ABC$ nhọn (các trường hợp khác làm tương tự), cho $M$ trùng với $H$ và đặt $S_{HBC} = S_a,\; S_{HAC} = S_b,\; S_{HAB} = S_c$. Chia $2$ vế của $(1)$ cho $S_{ABC}$ (ta gọi tắt là $S$), ta có:
$$\frac{S_a}{S}\overrightarrow{HA} + \frac{S_b}{S}\overrightarrow{HB} + \frac{S_c}{S}\overrightarrow{HC} = \vec{0}.$$
Từ đó làm tương tự lời giải ví dụ 5.6 ở trên, ta cũng có:
$$\frac{S_a}{S}LA^2 + \frac{S_b}{S}LB^2 + \frac{S_c}{S}LC^2 = LH^2 + \frac{S_a}{S}HA^2 + \frac{S_b}{S}HB^2 + \frac{S_c}{S}HC^2 \quad (3).$$

Nhận thấy hai tam giác $ABC$ và $HBC$ có cùng bán kính đường tròn ngoại tiếp là $R$, suy ra:
$$\begin{aligned}
\frac{S_a}{S} = \frac{S_{HBC}}{S_{ABC}} &= \frac{\dfrac{HB \cdot HC \cdot BC}{4R}}{\dfrac{AB \cdot BC \cdot CA}{4R}} = \frac{HB \cdot HC}{AB \cdot AC} \\
&= \frac{2R\sin\widehat{HCB} \cdot 2R\sin\widehat{HBC}}{bc} = \frac{4R^2\cos B \cos C}{bc} \\
&= \frac{(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)}{\dfrac{(abc)^2}{R^2}} = \frac{(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)}{16S^2}.
\end{aligned}$$
Hơn nữa:
$$HA^2 = (2R\sin\widehat{HCA})^2 = (2R\cos A)^2 = \left(2 \cdot \frac{abc}{4S} \cdot \frac{b^2 + c^2 - a^2}{2bc}\right)^2 = \frac{a^2(b^2 + c^2 - a^2)^2}{16S^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-05-orthocenter.svg' | relative_url }}" alt="Tam giác nhọn ABC với trực tâm H">
</figure>

Tính toán tương tự cho $\dfrac{S_b}{S},\; \dfrac{S_c}{S},\; HB^2,\; HC^2$ và áp dụng công thức $LA^2, LB^2, LC^2$, rồi thay vào $(3)$ ta được:
$$\begin{aligned}
LH^2 &= \frac{S_a}{S}(LA^2 - HA^2) + \frac{S_b}{S}(LB^2 - HB^2) + \frac{S_c}{S}(LC^2 - HC^2) \\
&= \frac{1}{16S^2(a^2 + b^2 + c^2)^2}\Biggl\{\left[\sum (c^2 + a^2 - b^2)(a^2 + b^2 - c^2)(2b^4c^2 + 2b^2c^4 - a^2b^2c^2)\right] \\
&\quad - (a^2 + b^2 + c^2)^2(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)(b^2 + c^2 - a^2) \cdot \frac{\sum a^2(b^2 + c^2 - a^2)}{16S^2}\Biggr\}.
\end{aligned}$$

Từ công thức Heron dễ thấy $\dfrac{\sum a^2(b^2 + c^2 - a^2)}{16S^2} = 1$, từ đó rút gọn ta được:
$$LH = \frac{1}{4S(a^2 + b^2 + c^2)}\sqrt{a^{10} + b^{10} + c^{10} + a^6b^2c^2 + a^2b^6c^2 + a^2b^2c^6 - a^8b^2 - a^8c^2 - b^8c^2 - b^8a^2 - c^8a^2 - c^8b^2}.$$

### Tính $LO$

Xét trường hợp tam giác $ABC$ nhọn (các trường hợp khác làm tương tự), cho $M$ trùng với $O$ và đặt $S_{OBC} = S_a,\; S_{OAC} = S_b,\; S_{OAB} = S_c$. Chia $2$ vế của $(1)$ cho $S_{ABC}$ (gọi tắt là $S$), ta có:
$$\frac{S_a}{S}\overrightarrow{OA} + \frac{S_b}{S}\overrightarrow{OB} + \frac{S_c}{S}\overrightarrow{OC} = \vec{0}.$$
Từ đó làm tương tự lời giải ví dụ 5.6 ở tài liệu $(*)$, ta cũng có:
$$\frac{S_a}{S}LA^2 + \frac{S_b}{S}LB^2 + \frac{S_c}{S}LC^2 = LO^2 + \frac{S_a}{S}OA^2 + \frac{S_b}{S}OB^2 + \frac{S_c}{S}OC^2 \quad (4).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-05-circumcenter.svg' | relative_url }}" alt="Tam giác nhọn ABC với tâm đường tròn ngoại tiếp O">
</figure>

Ta có:
$$S_a = S_{OBC} = \frac{1}{2}OB \cdot OC \cdot \sin\widehat{BOC} = R^2\sin A\cos A = 4R^2\sin^2 A \cdot \frac{1}{4}\cot A = \frac{a^2(b^2 + c^2 - a^2)}{16S}$$
(lưu ý $\cot A = \dfrac{b^2 + c^2 - a^2}{4S}$), suy ra:
$$\frac{S_a}{S} = \frac{S_{OBC}}{S} = \frac{a^2(b^2 + c^2 - a^2)}{16S^2}.$$

Tính toán tương tự cho $\dfrac{S_b}{S},\; \dfrac{S_c}{S}$, chú ý rằng $OA^2 = OB^2 = OC^2 = R^2 = \dfrac{a^2b^2c^2}{16S^2}$ và áp dụng công thức $LA^2, LB^2, LC^2$ rồi thay vào $(4)$ ta được:
$$\begin{aligned}
LO^2 &= \frac{S_a}{S}(LA^2 - OA^2) + \frac{S_b}{S}(LB^2 - OB^2) + \frac{S_c}{S}(LC^2 - OC^2) \\
&= \frac{a^2b^2c^2}{16S^2(a^2 + b^2 + c^2)^2}\left\{\left[\sum (b^2 + c^2 - a^2)(2b^2 + 2c^2 - a^2)\right] - (a^2 + b^2 + c^2)^2 \cdot \frac{\sum a^2(b^2 + c^2 - a^2)}{16S^2}\right\} \\
&= \frac{a^2b^2c^2}{16S^2(a^2 + b^2 + c^2)^2} \cdot 4(a^4 + b^4 + c^4 - a^2b^2 - b^2c^2 - c^2a^2)
\end{aligned}$$
(do $\dfrac{\sum a^2(b^2 + c^2 - a^2)}{16S^2} = 1$). Do đó:
$$LO = \frac{abc}{2S(a^2 + b^2 + c^2)}\sqrt{a^4 + b^4 + c^4 - a^2b^2 - b^2c^2 - c^2a^2}.$$

Các bạn cảm thấy thế nào nếu đặt dấu chấm hết ở đây! Được không, cũng được, nhưng không thoải mái. Bởi vì, ngoài các điểm $G, I, H, O$ còn có rất nhiều điểm khác, ví dụ như *điểm Gergonne, điểm Nagel, điểm Mittenpunkt, điểm Spieker, điểm Fermat, điểm Schiffler*, ... Khoảng cách từ điểm Lemoine tới chúng liệu có tính được không, và nếu có thì tính như thế nào? Câu trả lời xin dành cho các bạn trẻ yêu toán!
