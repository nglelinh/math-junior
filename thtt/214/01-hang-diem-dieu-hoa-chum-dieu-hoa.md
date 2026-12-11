---
layout: thtt_article
title: "Hàng điểm điều hòa, chùm điều hòa"
slug: "01-hang-diem-dieu-hoa-chum-dieu-hoa"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Quốc Hán (Nghệ An)"
issue: 214
month: "4"
year: 1995
magazine_pages: "1, 8"
pages: "1, 8"
lang: vi
permalink: /thtt/214/01-hang-diem-dieu-hoa-chum-dieu-hoa/
---

Sách giáo khoa hình học lớp 10 hiện lưu hành không trình bày các vấn đề trên, còn sách bài tập hình học lớp 10 thì giới thiệu phần «hàng điểm điều hòa» một cách sơ sài và bỏ qua phần «chùm điều hòa». Điều đó gây cho học sinh nhiều khó khăn trong việc giải các bài toán hình học sơ cấp. Trong bài này, tôi xin trình bày một cách có hệ thống hơn về hai vấn đề này.

**Định nghĩa 1:** Các điểm nằm trên một đường thẳng được gọi là một *hàng điểm*.

**Chú ý:** Nếu ba điểm $A, B, C$ nằm trên một đường thẳng, thì tồn tại số thực $\lambda$ sao cho $\overrightarrow{CA} = \lambda \overrightarrow{CB}$ (vì hai véctơ $\overrightarrow{CA}$ và $\overrightarrow{CB}$ cộng tuyến). Khi đó ta sẽ kí hiệu một cách hình thức $\dfrac{\overrightarrow{CA}}{\overrightarrow{CB}} = \lambda$, và nói rằng điểm $C$ chia $AB$ theo tỉ số $\lambda$.

Nếu $A$ và $B$ có tọa độ (trên trục qua $A, B$) là $a$ và $b$, thì tọa độ $c$ được tính bằng công thức $c = \dfrac{a - \lambda b}{1 - \lambda}$.

**Định nghĩa 2:** Cho hàng điểm $A, B, I, J$. Khi đó giá trị biểu thức
$$\frac{\overrightarrow{IA}}{\overrightarrow{IB}} : \frac{\overrightarrow{JA}}{\overrightarrow{JB}}$$
được gọi là *tỉ số kép* của bốn điểm đó (theo thứ tự) và được kí hiệu là $(ABIJ)$.

**Định nghĩa 3:** Hàng điểm $A, B, I, J$ được gọi là *hàng điểm điều hòa* nếu $(ABIJ) = -1$.

**Bài tập 1:** Cho $(ABIJ) = -1$. Chứng minh $(IJAB) = -1$.

**Thí dụ 1:** Cho hàng điểm điều hòa $ABIJ$ và $O$ là trung điểm của $AB$. Chứng minh $\overrightarrow{OI} \cdot \overrightarrow{OJ} = OA^2$.

*Giải:* Chọn trục tọa độ là *giá* của hàng điểm $A, B, I, J$ (tức là đường thẳng đi qua các điểm ấy), $a, b, m, n$ là các tọa độ của $A, B, I, J$.

Theo giả thiết: $(ABIJ) = -1$ suy ra:
$$\frac{a - m}{b - m} = -\frac{a - n}{b - n} \iff 2(ab + mn) = (a + b)(m + n). \tag{1}$$

Chọn gốc tọa độ là $O$, trung điểm của $AB$ thì $a + b = 0$, $|\overrightarrow{OA}| = |a|$, $|\overrightarrow{OI}| = |m|$, $|\overrightarrow{OJ}| = |n|$ nên từ (1) suy ra điều phải chứng minh.

Dùng kết quả (1), bạn hãy chứng minh:

**Bài tập 2:** Cho hàng điểm $ABIJ$. Gọi $O$ và $O'$ là các trung điểm của $AB$ và $IJ$. Chứng minh rằng $ABIJ$ là hàng điểm điều hòa khi và chỉ khi một trong các điều kiện sau đây được thỏa mãn:

1) $\dfrac{1}{\overline{IA}} + \dfrac{1}{\overline{IB}} = \dfrac{2}{\overline{IJ}}$ *(Hệ thức Đêcác)*

2) $\overrightarrow{OI} \cdot \overrightarrow{OJ} = OA^2$ *(Hệ thức Niutơn)*

3) $AB^2 + IJ^2 = 4O'O^2$ *(Hệ thức Mácloranh)*

**Định nghĩa 4:** Các đường thẳng cùng đi qua một điểm $S$ được gọi là *chùm đường thẳng*. Khi đó $S$ là tâm của chùm.

**Bài tập 3:** Cho chùm đường thẳng $S(a, b, c, d)$. Khi đó hai điều kiện sau đây là tương đương:

1) Đường thẳng bất kì cắt $a, b, c, d$ theo một hàng điểm điều hòa.

2) Đường thẳng bất kì song song với một trong bốn đường $a, b, c, d$ bị ba đường còn lại chắn thành hai đoạn bằng nhau.

*(Để chứng minh bài tập này, bạn có thể dùng định lí Talét).*

**Định nghĩa 5:** Chùm đường thẳng $S(a, b, c, d)$ có các tính chất ở bài tập 3 được gọi là *chùm điều hòa* và kí hiệu là $S(a, b, c, d) = -1$.

**Thí dụ 2:** Cho chùm điều hòa $S(a, b, c, d)$ có $c \perp d$. Khi đó $c, d$ là phân giác của các góc tạo bởi $a$ và $b$ (kể cả góc tù).

*Giải:* Từ một điểm $I$ trên $c$ kẻ đường thẳng song song với $d$, cắt $a, b$ tại $M$ và $N$. Khi đó $MI = IN$ (vì $S(a, b, c, d) = -1$) và $SI \perp MN$ (vì $c \perp d$) nên $\triangle SMN$ cân tại $S \implies SI$ là phân giác trong của $\triangle SMN$. Từ đó suy ra điều phải chứng minh.

**Bài tập 4:** Phát biểu và chứng minh các mệnh đề đảo của thí dụ 2.

Với các kết quả đã trình bày trên, mời các bạn giải các bài tập sau:

**Bài tập 5:** Cho tam giác $ABC$, $AD$ và $AE$ là phân giác trong và phân giác ngoài của tam giác đó. Chứng minh $(AB, AC, AD, AE)$ là chùm điều hòa.

**Bài tập 6:** Cho góc $xOy$ và một điểm $M$ cố định trên phân giác của góc đó. Đường thẳng quay quanh $M$ cắt $Ox$ và $Oy$ tại $A$ và $B$. Chứng minh $\dfrac{1}{OA} + \dfrac{1}{OB}$ nhận một giá trị không đổi *(dùng hệ thức Đêcác)*.

**Bài tập 7:** Từ một điểm $S$ ngoài đường tròn $(O)$, bán kính $R$ ta vẽ hai tiếp tuyến $ST, ST'$ và cát tuyến $SAB$ tới đường tròn. Đường thẳng kẻ từ $A$, $\perp OT$ cắt $TT'$ và $TB$ tại $C$ và $D$. Chứng minh $AC = CD$ *(tạp chí T.H và T.T, số 194, tháng 8-1993)*.

**Bài tập 8:** Cho tam giác $ABC$ ($AB < AC$), $AD$ là phân giác trong và $AM$ là trung tuyến tam giác đó. Chứng minh:
$$\operatorname{tg}\widehat{DAM} = \operatorname{tg}^2\frac{A}{2} \cdot \operatorname{tg}\frac{B - C}{2}$$
*(Đề thi tuyển vào Đại học, năm 1987 cho các trường miền Bắc)*.

**Bài tập 9:** Cho đường tròn $(O)$, đường kính $AB$, $M$ và $N$ là trung điểm của $AO$ và $BO$ và $S$ là một điểm trên đường tròn. $SO, SM, SN$ cắt $(O)$ tại $P, Q$ và $T$. $PQ$ cắt $AB$ tại $H$. Chứng minh $HT$ là tiếp tuyến của đường tròn $(O)$.
*(Các bài tập 8 và 9, hãy sử dụng hệ thức Niutơn để giải).*

**Bài tập 10:** Cho hình chóp $SABCD$, đáy $ABCD$ là hình bình hành. Một mặt phẳng $(P)$ cắt $SA, SB, SC, SD$ theo thứ tự tại $K, L, M, N$. Chứng minh
$$\frac{SA}{SK} + \frac{SC}{SM} = \frac{SB}{SL} + \frac{SD}{SN}$$
*(Đề 57, Vb, bộ «Đề thi tuyển sinh, 1993»)*.
