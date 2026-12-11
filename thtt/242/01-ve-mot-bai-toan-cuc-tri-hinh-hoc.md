---
layout: thtt_article
title: "Về một bài toán cực trị hình học"
slug: "01-ve-mot-bai-toan-cuc-tri-hinh-hoc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn (TP Hồ Chí Minh)"
issue: 242
month: "08"
year: 1997
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/242/01-ve-mot-bai-toan-cuc-tri-hinh-hoc/
---

Cực trị hình học là một đề tài luôn hấp dẫn những người yêu toán.

Bài viết này nhằm trao đổi cùng bạn đọc chung quanh một bài toán đơn giản về cực trị hình học, giúp ta giải một số bài toán khác khá hay.

### Bài toán S

Cho đường tròn $(O; R)$, dây cung $BC$ và $A$ là điểm chuyển động trên cung lớn (cung nhỏ) $BC$. Xác định vị trí của điểm $A$ để diện tích tam giác $ABC$ lớn nhất.

Bài toán có viết nhiều cách giải. Sau đây là một cách giải điển hình. Gọi $A'$ là điểm chính giữa của cung lớn (cung nhỏ) $BC$. Vẽ $xy$ là tiếp tuyến của đường tròn $(O; R)$ tại $A'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-01-cuc-tri-1.svg' | relative_url }}" alt="Hình minh họa Bài toán S — Đường tròn (O, R), dây BC, tiếp tuyến xy tại A'">
  <figcaption>Minh họa Bài toán S</figcaption>
</figure>

Suy ra mọi điểm $A$ thuộc cung lớn (cung nhỏ) $BC$ đều nằm giữa hai đường thẳng song song $xy$ và $BC$. $A \neq A'$ thì khoảng cách từ $A$ đến $BC$ nhỏ hơn khoảng cách từ $A'$ đến $BC$, do đó $S_{(ABC)} < S_{(A'BC)}$. Dùng kí hiệu $S_{(ABC)_{\max}}$ thay cho "diện tích tam giác $ABC$ đạt giá trị lớn nhất", ta có $S_{(ABC)_{\max}} \Leftrightarrow A \equiv A'$.

Bài toán S có thể phát biểu dưới dạng khác:

### Bài toán 1

Trong tất cả các tam giác $ABC$ có độ dài cạnh $BC$ và góc $A$ không đổi, tìm tam giác có diện tích lớn nhất.

Và hơn nữa nếu hai điểm $D, E$ cố định ($D \in BC, E \in BC$) thì $S_{(ADE)_{\max}} \Leftrightarrow A \equiv A'$.

Ta có Bài toán 2.

### Bài toán 2

Cho $BC$ là dây cung cố định của đường tròn $(O; R)$; $D$ và $E$ là hai điểm cố định thuộc đường thẳng $BC$, $A$ là điểm chuyển động trên cung lớn (cung nhỏ) $BC$. Xác định vị trí của điểm $A$ để $S_{(ADE)}$ đạt giá trị lớn nhất.

Và như vậy chúng ta cũng có Bài toán 3 sau.

### Bài toán 3

Cho đường tròn $(O; R)$ và đoạn thẳng $BC$ cố định, $A$ là điểm chuyển động trên đường tròn. Xác định vị trí của điểm $A$ để $S_{(ABC)}$ đạt giá trị lớn nhất.

Ta lại biết khi $A$ chuyển động trên cung lớn (cung nhỏ) $BC$ thì tâm $I$ của đường tròn nội tiếp tam giác $ABC$ chuyển động trên cung chứa góc $\alpha = 90^\circ + \dfrac{A}{2}$ dựng trên đoạn $BC$.

Do đó $S_{(IBC)_{\max}} \Leftrightarrow I \equiv I' \Leftrightarrow A \equiv A'$ ($I'$ là điểm chính giữa của cung chứa góc $\alpha$).

Ta có Bài toán 4.

### Bài toán 4

Cho $BC$ là dây cung cố định của đường tròn $(O; R)$, $A$ là điểm chuyển động trên cung lớn (cung nhỏ) $BC$, $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Xác định vị trí của điểm $A$ để diện tích tam giác $IBC$ đạt giá trị lớn nhất.

Và nếu chú ý rằng khi $A$ chuyển động trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn thì trực tâm $H$ thuộc cung chứa góc $\beta = 180^\circ - A$ dựng trên đoạn $BC$.

Do đó $S_{(HBC)_{\max}} \Leftrightarrow H \equiv H' \Leftrightarrow A \equiv A'$ ($H'$ là điểm chính giữa của cung chứa góc $\beta$). Ta có Bài toán 5.

### Bài toán 5

Cho $BC$ là dây cung cố định của đường tròn $(O; R)$, $A$ là điểm chuyển động trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn. Gọi $H$ là trực tâm của tam giác $ABC$. Xác định vị trí của điểm $A$ để diện tích tam giác $HBC$ đạt giá trị lớn nhất.

Và nếu gọi $K$ là trung điểm của $BC$ thì dễ dàng chứng minh được $AH = 2 \times OK$ (không đổi), $AD$ là đường cao của tam giác $ABC$ thì $AD_{\max} \Leftrightarrow HD_{\max}$. Ta lại có bài toán mới.

### Bài toán 6

Cho $BC$ là dây cung cố định của đường tròn $(O; R)$, $A$ là điểm chuyển động trên cung lớn $BC$. Gọi $H$ là trực tâm và $AD$ là đường cao của tam giác nhọn $ABC$. Xác định vị trí của điểm $A$ để đoạn thẳng $HD$ có độ dài lớn nhất.

Mặt khác, vẽ $AD, BE, CG$ lần lượt là các đường cao của tam giác $ABC$. Dựa vào kiến thức về tam giác đồng dạng, ta chứng minh được:
$$S_{(ABC)} = \frac{R}{2}(DE + EG + GD) = \frac{R}{2} P_{(DEG)}$$
với $P_{(DEG)}$ là chu vi tam giác $DEG$.

Ta có $P_{(DEG)_{\max}} \Leftrightarrow S_{(ABC)_{\max}} \Leftrightarrow A \equiv A'$. Ta đến với Bài toán 7.

### Bài toán 7

Cho $BC$ là dây cung cố định của đường tròn $(O; R)$, $A$ là điểm chuyển động trên cung lớn $BC$, $AD, BE, CG$ là các đường cao của tam giác $ABC$. Xác định vị trí của điểm $A$ để tam giác $DEG$ có chu vi lớn nhất.

Bài toán sau đây (bài 4, thi học sinh giỏi toán quốc gia lớp 9, 1995 – 1996) có thể đưa về Bài 3 ở trên.

### Bài toán 8

Cho đường tròn $(C)$ nằm trong góc $xOy$ (đường tròn $(C)$ không có điểm chung với các cạnh của góc $xOy$). Hãy tìm trên đường tròn $(C)$ một điểm $M$ sao cho tổng các khoảng cách từ $M$ đến hai đường thẳng chứa các cạnh của góc $xOy$ là nhỏ nhất.

Dựng $A \in Ox$, $B \in Oy$ sao cho $OA = OB$, $AB$ tiếp xúc với $(C)$ tại $M_1$ và $(C)$ nằm trong tam giác $OAB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-01-cuc-tri-2.svg' | relative_url }}" alt="Hình minh họa Bài toán 8 — Đường tròn (C) nằm trong góc xOy và tam giác cân OAB">
  <figcaption>Minh họa Bài toán 8</figcaption>
</figure>

Gọi $h_1, h_2$ là khoảng cách từ điểm $M$ đến $Ox, Oy$. Ta có $OA, OB, AB, S_{(OAB)}$ không đổi. Do đó:
$$(h_1 + h_2)_{\min} \Leftrightarrow S_{(MAB)_{\max}} \Leftrightarrow M \equiv M'.$$

Dễ thấy $CM' \parallel Oz$ ($Oz$ là tia phân giác của góc $xOy$).

Liệu thay "nhỏ nhất" ở bài toán này bởi "lớn nhất", có thể sử dụng cách giải trên giải được bài toán chăng?

"Gia công" Bài toán S, ta có bài toán hay sau:

### Bài toán 9

Trong tất cả các tứ giác nội tiếp trong đường tròn $(O; R)$, tìm tứ giác có diện tích lớn nhất.

"Họ hàng" với Bài toán S là Bài toán P:

### Bài toán P

Cho đường tròn $(O; R)$, dây cung $BC$ và $A$ là điểm chuyển động trên cung lớn (cung nhỏ) $BC$. Xác định vị trí của điểm $A$ để chu vi tam giác $ABC$ lớn nhất.

Các bạn hãy tìm nhiều lời giải cho Bài toán P và tìm các bài toán mà khi sử dụng kết quả Bài toán P có thể cho lời giải đẹp.
