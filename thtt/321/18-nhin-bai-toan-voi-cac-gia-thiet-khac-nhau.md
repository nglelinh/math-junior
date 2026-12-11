---
layout: thtt_article
title: "Nhìn bài toán với các giả thiết khác nhau"
slug: "18-nhin-bai-toan-voi-cac-gia-thiet-khac-nhau"
section: "Diễn đàn dạy học toán"
author: "Bùi Quang Trường (ĐH Xây dựng)"
issue: 321
month: "03"
year: 2004
magazine_pages: "Bìa 3, tiếp tr. 25"
pages: "Bìa 3, tiếp tr. 25"
lang: vi
permalink: /thtt/321/18-nhin-bai-toan-voi-cac-gia-thiet-khac-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/bui-quang-truong.webp' | relative_url }}" alt="Chân dung PGS. TS Bùi Quang Trường">
  <figcaption>PGS. TS Bùi Quang Trường</figcaption>
</figure>

*PGS. TS Bùi Quang Trường sinh ngày 28.11.1953 tại quận Hoàn Kiếm, Hà Nội, giảng viên trường ĐH Xây dựng. Khi còn là học sinh đã 3 lần được nhận giải thưởng của Bác Hồ, 2 lần được nhận giải thưởng của tạp chí THTT. Là người say mê nghiên cứu toán học sơ cấp, đặc biệt là phương trình vô định và lí thuyết số, ông đã in 7 cuốn sách về toán, 11 bài trên THTT. Ông coi việc học toán và giải toán là niềm vui, sự giải trí, là nhân tố góp phần tạo nên con người điềm tĩnh, sáng suốt, trẻ trung, coi THTT là tài liệu gối đầu giường và là nguồn cảm hứng vô tận.*

Bạn có những cách nào để tìm tọa độ điểm $M$ đối xứng với điểm $A(3, 4)$ qua đường thẳng $(d): -2x + 5y + 7 = 0$ trên mặt phẳng tọa độ $Oxy$? Chắc là không khó, chỉ cần viết phương trình (PT) đường thẳng $\Delta$ qua $A$, vuông góc với $d$:
$$(\Delta): \begin{cases} x = 3 - 2t \\ y = 4 + 5t \end{cases}, \; t \in \mathbb{R}.$$
Cho hai đường thẳng này cắt nhau ta tìm được $t = -\dfrac{21}{29}$, nghĩa là tọa độ giao điểm của $d$ và $\Delta$ là $I\left(4\dfrac{13}{29}, \dfrac{11}{29}\right)$. Từ đó tìm được tọa độ điểm $M$ nhờ công thức $\begin{cases} x_M = 2x_I - x_A \\ y_M = 2y_I - y_A. \end{cases}$

Bạn cũng có thể lấy $I(x_0, y_0)$ trên $d$, tức là $y_0 = \dfrac{-7 + 2x_0}{5}$, khai thác tính chất: véctơ $\overrightarrow{AI}$ cùng phương với véctơ pháp tuyến của đường thẳng $d$ để tìm ra tọa độ điểm $I$, từ đó suy ra tọa độ của $M$.

Bạn có thể áp dụng các cách trên để giải bài toán sau:

*Viết PT ba đường thẳng chứa các cạnh của một tam giác biết tọa độ một đỉnh là $(-4, 1)$ và PT hai đường phân giác trong là $x + y - 6 = 0 \ (d_1)$ và $-x + 2y + 1 = 0 \ (d_2)$.*

Giả sử $ABC$ là tam giác cần tìm với $A(-4, 1)$. Dễ thử được các đường thẳng $d_1, d_2$ đều không đi qua $A$. Ta hãy vẽ phác $\triangle ABC$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/nhin-bai-toan-hinh-1-phan-giac.svg' | relative_url }}" alt="Hình 1: Tam giác ABC với hai đường phân giác d1, d2 và hai điểm đối xứng A1, A2">
  <figcaption>Hình 1</figcaption>
</figure>

Đây rồi, nếu lấy các điểm $A_1, A_2$ đối xứng với $A$ lần lượt qua các đường thẳng $d_1, d_2$ thì các điểm $A_1, A_2$ nằm trên đường thẳng $BC$. Bài toán đã có hướng giải quyết nhờ dựa vào tính chất của đường phân giác: hai cạnh của một góc đối xứng với nhau qua đường phân giác của góc đó. Ta tìm được tọa độ của $B, C$ rồi viết PT của $AB, AC$.

Chắc bạn rất phấn khởi vì đã giải được một bài toán. Nhưng từ cách giải này có thể giải được bài toán tương tự khi thay đổi giả thiết hay không? Nếu điểm đã cho nằm trên một đường phân giác $d_1$ hoặc $d_2$ thì sao? Chẳng hạn biết điểm $B$ có tọa độ $(3, 3)$ thuộc đường thẳng $d_1$. Bạn lại có thể đau đầu đấy vì cách làm trên không thể áp dụng cho trường hợp này. Bị bài toán mới ám ảnh, nhưng bạn vẫn có thể bám vào tính chất của đường phân giác và chợt thấy rằng: nếu gọi $k_1, k_2, k$ lần lượt là hệ số góc của đường thẳng $BA, BC, d_1$ thì từ
$$\operatorname{tg}(BA, d_1) = \operatorname{tg}(d_1, BC) \quad \text{có} \quad \frac{k_1 - k}{1 + k_1 k} = \frac{k - k_2}{1 + k_2 k}.$$
Ta tìm được $k_2$ và tương tự tìm được hệ số góc $k_3$ của đường thẳng $CA$. Ở đây có điều gì đó hơi lạ! Thật vậy thấy ngay bài toán có vô số nghiệm hình vì ứng với mỗi giá trị tùy chọn của $k_1$ sẽ có một tam giác thỏa mãn đề bài. Lần này bạn thật sự hài lòng.

Nhưng nếu giả thiết về $d_1, d_2$ lại thay đổi, chẳng hạn là hai đường cao, hai đường trung tuyến, hai đường trung trực của hai cạnh thì sao? Chúng tôi tin là bạn sẽ giải quyết được, tuy nhiên cũng xin giới thiệu để các bạn tự đối chiếu với cách thiết lập PT đường thẳng chứa các cạnh của $\triangle ABC$ trên mặt phẳng tọa độ $Oxy$ trong một số trường hợp dưới đây.

**Trường hợp 1.** *Biết tọa độ $A$ và PT hai đường cao không qua $A$.*
- Lập PT đường thẳng $AC$ qua $A$ và vuông góc với $d_1$.
- Lập PT đường thẳng $AB$ qua $A$ và vuông góc với $d_2$.
- Tìm tọa độ $B, C$ suy ra PT đường thẳng $BC$.

**Trường hợp 2.** *Biết tọa độ $B$, PT đường cao $d_1$ qua $B$ và PT đường cao $d_2$ (qua $C$).*
- Lập PT đường thẳng $\Delta$ chứa cạnh $BA$ ($\Delta$ qua $B$ và vuông góc với $d_2$).
- Chọn điểm $A$ bất kì trên $\Delta$ ($A \neq B$), lập PT đường thẳng $AC$ vuông góc với $d_1$, cho đường này cắt $d_2$ để tìm tọa độ $C$.

Bài toán có vô số nghiệm hình vì ứng với mỗi $A \in \Delta$ sẽ có một tam giác thỏa mãn.

**Trường hợp 3.** *Biết tọa độ $A$, PT hai trung tuyến $d_1, d_2$ (lần lượt qua $B$, qua $C$) (hình 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/nhin-bai-toan-hinh-2-trung-tuyen-a.svg' | relative_url }}" alt="Hình 2: Biết tọa độ A và hai trung tuyến d1, d2">
  <figcaption>Hình 2</figcaption>
</figure>

- Tìm tọa độ trọng tâm $G$ của $\triangle ABC$ ($d_1$ cắt $d_2$ tại $G$).
- Tìm tọa độ điểm $D$ đối xứng với $A$ qua $G$.
- Lập PT đường thẳng $d'_1$ qua $D$ và song song với $d_1$.
- Tìm tọa độ $C$ là giao điểm của $d'_1$ và $d_2$. Tọa độ $B$ cũng được xác định tương tự.

**Trường hợp 4.** *Biết tọa độ $B$ và PT hai đường trung tuyến $d_1, d_2$ (lần lượt qua $B$, qua $C$) (hình 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/nhin-bai-toan-hinh-3-trung-tuyen-b.svg' | relative_url }}" alt="Hình 3: Biết tọa độ B và hai trung tuyến d1, d2">
  <figcaption>Hình 3</figcaption>
</figure>

- Tìm tọa độ trọng tâm $G$ của $\triangle ABC$.
- Tìm tọa độ điểm $B_1$ đối xứng với $B$ qua $G$.
- Lập PT đường thẳng $\Delta_1$ qua $B_1$ và song song với $d_2$.
- Tìm tọa độ $I$, trung điểm của $GB_1$.
- Chọn một điểm $A$ thích hợp trên $\Delta_1$, tìm tọa độ $C$ ($C$ đối xứng với $A$ qua $I$).

Bài toán có vô số nghiệm hình.

**Trường hợp 5.** *Biết tọa độ $A$; PT hai đường trung trực $d_1, d_2$ (của $AB$ và của $AC$) (hình 4).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/nhin-bai-toan-hinh-4-trung-truc.svg' | relative_url }}" alt="Hình 4: Biết tọa độ A và hai đường trung trực d1, d2">
  <figcaption>Hình 4</figcaption>
</figure>

- Lập PT đường thẳng $\Delta_1$ qua $A$ và vuông góc với $d_2$.
- Tìm tọa độ giao điểm $M$ của $\Delta_1$ và $d_2$.
- Tìm tọa độ điểm $C$ đối xứng với $A$ qua $M$. Tương tự, tìm được tọa độ $B$.

**Trường hợp 6.** *Biết tọa độ $B$ và PT hai đường trung trực (của $AB$ và của $AC$).*

Ta chỉ cần tìm tọa độ điểm $A$ đối xứng với $B$ qua $d_1$, rồi tìm tọa độ $C$ đối xứng với $A$ qua $d_2$.

Có vẻ như các vấn đề đã được giải quyết bởi vì hình như chúng ta đã xét đủ các trường hợp có liên quan đến các đường đặc biệt trong tam giác. Nhưng chưa!

1. Chúng ta chưa xét bài toán với giả thiết cho biết PT hai đường phân giác ngoài (chắc là lí thú lắm đây!).
2. Khi xét bài toán biết tọa độ $B$, PT đường phân giác trong $d_1$ qua $B$, PT phân giác trong $d_2$ chúng ta đã gọi $k_1$ là hệ số góc của đường thẳng $BA$, từ đó tìm được lời giải. Nhưng xét đường thẳng có hệ số góc là đã đương nhiên coi nó là đường ngang hoặc xiên. Nếu nó lại là đường thẳng đứng có dạng $x = m$ thì sao?

Mong được tiếp tục trao đổi với các bạn.
