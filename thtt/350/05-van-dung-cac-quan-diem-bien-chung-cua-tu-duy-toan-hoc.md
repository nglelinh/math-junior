---
layout: thtt_article
title: "Vận dụng các quan điểm biện chứng của tư duy toán học trong dạy – học Toán"
slug: "05-van-dung-cac-quan-diem-bien-chung-cua-tu-duy-toan-hoc"
section: "Diễn đàn dạy học toán"
author: "Đào Tam (GV khoa Toán ĐH Vinh)"
issue: 350
month: "08"
year: 2006
magazine_pages: "8–9, 14"
pages: "8–9, 14"
lang: vi
permalink: /thtt/350/05-van-dung-cac-quan-diem-bien-chung-cua-tu-duy-toan-hoc/
---

Bên cạnh việc giải bài tập từ sách tham khảo và tạp chí, việc khai thác tiềm năng kiến thức trong SGK bằng cách nhìn biện chứng giúp học sinh phát triển, mở rộng bài toán cơ bản thành nhiều bài toán tổng quát sâu sắc.

### a. Xem xét đối tượng toán học trong mối liên hệ giữa cái chung và cái riêng

#### Thí dụ 1

Từ bài toán SGK Hình học 10: *"Nếu $G$ là trọng tâm $\triangle ABC$ thì $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \overrightarrow{0}$"*, ta phát triển theo hai hướng:

- **Hướng 1 (theo quan điểm diện tích):** Vì $S_{GBC} = S_{GCA} = S_{GAB} = \dfrac{1}{3}S$, hệ thức trở thành $\dfrac{1}{3}S\overrightarrow{GA} + \dfrac{1}{3}S\overrightarrow{GB} + \dfrac{1}{3}S\overrightarrow{GC} = \overrightarrow{0}$. Tổng quát cho điểm $O$ bất kì nằm trong $\triangle ABC$ (đặt $S_1 = S_{OBC}, S_2 = S_{OCA}, S_3 = S_{OAB}$):

$$S_1\overrightarrow{OA} + S_2\overrightarrow{OB} + S_3\overrightarrow{OC} = \overrightarrow{0} \Leftrightarrow \overrightarrow{OA} = -\frac{S_2}{S_1}\overrightarrow{OB} - \frac{S_3}{S_1}\overrightarrow{OC} \qquad (1).$$

*Chứng minh:* Dựng hình bình hành $OEAF$ nhận $OA$ làm đường chéo với $E \in BO$, $F \in CO$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/dd-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình bình hành OEAF chứng minh hệ thức diện tích vectơ">
  <figcaption>Hình 1</figcaption>
</figure>

Theo quy tắc hình bình hành:

$$\overrightarrow{OA} = \overrightarrow{OE} + \overrightarrow{OF} = -\frac{OE}{OB}\overrightarrow{OB} - \frac{OF}{OC}\overrightarrow{OC} = -\frac{S_{COE}}{S_1}\overrightarrow{OB} - \frac{S_{BOF}}{S_1}\overrightarrow{OC} = -\frac{S_2}{S_1}\overrightarrow{OB} - \frac{S_3}{S_1}\overrightarrow{OC}$$

(do $AE \parallel OC$ và $AF \parallel OB$). $\square$

*Nhận xét:*
1. Nếu $O$ nằm ngoài $\triangle ABC$, thuộc miền góc tạo bởi hai tia $CA, CB$ thì $S_1\overrightarrow{OA} + S_2\overrightarrow{OB} - S_3\overrightarrow{OC} = \overrightarrow{0}$.
2. Tổng quát cho mọi $O$ trong mặt phẳng $(ABC)$ không thuộc các đường thẳng chứa cạnh: tồn tại bộ dấu $\pm$ thích hợp sao cho $\pm S_1\overrightarrow{OA} \pm S_2\overrightarrow{OB} \pm S_3\overrightarrow{OC} = \overrightarrow{0}$.

- **Hướng 2 (tính cộng tuyến):** Với trọng tâm $G$, ba vectơ $\overrightarrow{GA}, \overrightarrow{GB}, \overrightarrow{GC}$ đôi một khác phương và tổng hai vectơ bất kì cộng tuyến với vectơ còn lại. Tổng quát: *"Cho $n$ vectơ đôi một khác phương sao cho tổng của $n - 1$ vectơ bất kì cộng tuyến với vectơ còn lại. Chứng minh tổng $n$ vectơ đó bằng $\overrightarrow{0}$."*

#### Thí dụ 2

Trong hình vuông, hình thoi (hai đường chéo vuông góc) hay hình chữ nhật, hình bình hành ($O$ là trung điểm đường chéo), tứ giác $ABCD$ có hai đường chéo cắt nhau tại $O$ đều thỏa mãn:

$$AB^2 + BC^2 + CD^2 + DA^2 = 2(OA^2 + OB^2 + OC^2 + OD^2) \qquad (2).$$

So sánh các trường hợp riêng dẫn tới định lí tổng quát: *"Tứ giác $ABCD$ có hai đường chéo cắt nhau tại $O$ thỏa mãn $(2)$ khi và chỉ khi hai đường chéo vuông góc nhau hoặc $O$ là trung điểm của một trong hai đường chéo."*

### b. Xem xét đối tượng theo quan điểm vận động biến đổi

#### Thí dụ 3

Từ bài toán SGK Hình học 10: *"Cho góc $xOy$ và điểm $A$ trong góc đó. Dựng đường tròn qua $A$ và tiếp xúc với $Ox, Oy$"* (giải bằng phép vị tự tâm $O$), xem điểm $A$ là trường hợp đặc biệt của đường tròn bán kính $0$, ta mở rộng thành bài toán: *"Cho góc $xOy$ và đường tròn $(S)$ tâm $I$ bán kính $R$ nằm trong góc. Dựng đường tròn $(\mathcal{C})$ tiếp xúc với $Ox, Oy$ và tiếp xúc với $(S)$."*

Quy về dựng đường tròn $(K)$ tâm $K$ bán kính $d$ đi qua $I$ và tiếp xúc hai tia $O'x', O'y'$ song song và cách đều $Ox, Oy$ một khoảng $R$; khi đó đường tròn $(\mathcal{C})$ cần dựng có tâm $K$, bán kính $d - R$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/dd-hinh-2.svg' | relative_url }}" alt="Hình 2 — Dựng đường tròn (C) tiếp xúc hai cạnh góc xOy và đường tròn (S)">
  <figcaption>Hình 2</figcaption>
</figure>

### Bài tập

- **Bài tập 1.** Trình bày các cách tổng quát hóa bài toán: *"Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$ có độ dài các cạnh $a, b, c$. Chứng minh $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \overrightarrow{0}$."*
- **Bài tập 2.** Tổng quát hóa bài toán: *"Cho $\triangle MNP$. Qua $M, N, P$ vẽ các đường thẳng $a, b, c$ lần lượt song song với $NP, MP, MN$ đôi một cắt nhau tại $A, B, C$. Chứng minh $M, N, P$ là trung điểm các cạnh $\triangle ABC$."*
