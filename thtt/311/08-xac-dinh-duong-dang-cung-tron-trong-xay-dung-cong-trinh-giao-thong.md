---
layout: thtt_article
title: "Xác định đường dạng cung tròn trong xây dựng công trình giao thông"
slug: "08-xac-dinh-duong-dang-cung-tron-trong-xay-dung-cong-trinh-giao-thong"
section: "Toán học và đời sống"
author: "Ngô Văn Đang (Phú Thọ)"
issue: 311
month: "05"
year: 2003
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/311/08-xac-dinh-duong-dang-cung-tron-trong-xay-dung-cong-trinh-giao-thong/
---

Trong hình học, một đường tròn được xác định khi ta biết tâm và bán kính. Nhưng để xác định những cung tròn có bán kính lớn ngoài thực địa có địa hình phức tạp như việc triển khai thi công những đoạn đường cong trong xây dựng cầu đường lại không đơn giản là phải cần biết $2$ yếu tố trên. Thực tế trong các bản vẽ thiết kế đường và công trình trên đường, tâm của cung tròn chỉ có ý nghĩa về lí thuyết trong thiết kế bình đồ (sơ đồ mặt bằng công trình), còn khi triển khai thi công người ta không cần xác định vị trí của nó và nhiều khi không thể xác định được. Vậy làm thế nào để dựng đường cung tròn mà không cần sử dụng trực tiếp đến vị trí tâm và bán kính.

Trước khi vào giải quyết bài toán trên, để tiện theo dõi ta thống nhất $3$ vấn đề có liên quan là:

1) Các yếu tố hình học trong thiết kế đường (hình 1): đỉnh góc chuyển hướng (góc ngoặt) là $Đ$, góc chuyển hướng $\alpha$, tâm cung tròn $O$, góc ở tâm $\Omega$ (dễ thấy $\Omega = \alpha$), bán kính $R$, các tiếp điểm: tiếp điểm đầu $A$, tiếp điểm cuối $B$, chiều dài cung tròn $k$, chiều dài tiếp tuyến $t$, điểm giữa cung tròn (phân cự) $P$, chiều dài phân cự $ĐP = p$. Góc $\alpha$ đo được trong quá trình khảo sát, $R$ xác định theo yêu cầu thiết kế. Từ $\alpha, R$ người ta tính được các giá trị của $t, k, p$:
$$t = R\operatorname{tg}\frac{\alpha}{2}, \quad k = \frac{\pi R\alpha^\circ}{180^\circ}, \quad p = R\left(\frac{1}{\cos(\alpha/2)} - 1\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giao-thong-hinh-1.svg' | relative_url }}" alt="Hình 1 — Các yếu tố hình học của cung tròn đường giao thông">
  <figcaption>Hình 1</figcaption>
</figure>

2) Trong đo đạc người ta cũng lập một hệ trục tọa độ vuông góc để xác định vị trí của một điểm bất kì trên mặt đất nhưng trục tung và trục hoành được đổi chỗ cho nhau so với hệ trục tọa độ Đề-các trong sách giáo khoa.

3) Trong xây dựng cầu đường, việc xác định một cung tròn được hiểu là xác định những điểm riêng lẻ thuộc cung tròn đó, dĩ nhiên càng xác định nhiều điểm thì độ chính xác càng cao.

Trở lại bài toán trên: cho một cung tròn có các giá trị $\alpha, R, t, k, p$ được ghi trong thiết kế và biết $3$ điểm $A, B, P$. Hãy xác định nhiều điểm khác thuộc cung tròn đó trên thực địa.

## Phương pháp tọa độ

Lập một hệ trục tọa độ vuông góc $xAy$ đi qua tiếp điểm $A$ (hình 2). Giả sử có điểm $M_1(x_1, y_1)$ thuộc cung tròn với $x_1 = AN, y_1 = AK$. Qua tâm $O$ dựng nửa đường thẳng $Oz \parallel Ax$. Đường thẳng $NM_1$ cắt $Oz$ tại $H$. Ta thấy ngay rằng $x_1 = AN = OH$. Vì $M_1$ thuộc đường tròn tâm $O$ nên:
$$OH^2 + HM_1^2 = OM_1^2 \iff x_1^2 + (R - y_1)^2 = R^2 \iff y_1 = R - \sqrt{R^2 - x_1^2} = R\left(1 - \sqrt{1 - \frac{x_1^2}{R^2}}\right). \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giao-thong-hinh-2.svg' | relative_url }}" alt="Hình 2 — Phương pháp tọa độ xác định cung tròn">
  <figcaption>Hình 2</figcaption>
</figure>

Ta xác định $M$ ngược với quá trình phân tích đó: Trên trục $Ax$, từ $A$ lần lượt đặt các đoạn $x_1, x_2, \dots, x_n$ ($0 < x_1 < x_2 < \dots < x_n < R$), theo (1) ta tính được các giá trị tương ứng của $y_1, y_2, \dots, y_n$, từ đó xác định được các điểm $M_i$ với tọa độ $M_i(x_i, y_i)$ ($i = 1, 2, \dots, n$) thuộc cung tròn tâm $O$, bán kính $R$.

## Phương pháp dựng nhiều tiếp tuyến

Chia góc $\Omega = \alpha$ ra $n$ phần sao cho $\delta = \dfrac{\Omega}{n}$ khá nhỏ (hình 3). Tại các điểm $A_1, A_2, \dots, A_{n-1}$ thuộc cung tròn mà $\widehat{AOA_1} = \widehat{A_1OA_2} = \dots = \widehat{A_{n-1}OB} = \delta$ dựng các tiếp tuyến với cung tròn đã cho, các cặp tiếp tuyến tại $A$ và $A_1$, $A_1$ và $A_2$, ... lần lượt cắt nhau tại $B_1, B_2, \dots, B_n$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giao-thong-hinh-3.svg' | relative_url }}" alt="Hình 3 — Phương pháp dựng nhiều tiếp tuyến">
  <figcaption>Hình 3</figcaption>
</figure>

Dễ dàng chứng minh được rằng các tam giác $B_1OB_2, B_2OB_3, \dots, B_{n-1}OB_n$ là những tam giác cân bằng nhau và:
$$B_1B_2 = B_2B_3 = \dots = B_{n-1}B_n = 2R\operatorname{tg}\frac{\delta}{2} = 2AB_1 = 2B_nB.$$
Ta có $\widehat{B_1A_1A} = \widehat{B_1AA_1} = \dfrac{\delta}{2}$ (2 góc nội tiếp đều bằng nửa góc ở tâm cùng chắn một cung) và $\widehat{ĐB_1A_1} = \widehat{B_1AA_1} + \widehat{B_1A_1A} = \delta$. Tương tự các góc chuyển hướng tại $B_2, B_3, \dots, B_n$ đều có giá trị bằng $\delta$.

Ta xác định $A_1, A_2, \dots, A_{n-1}$ ngược với quá trình phân tích đó: Trên $AĐ$ và từ $A$ đo $AB_1 = R\operatorname{tg}\dfrac{\delta}{2}$, tại $B_1$ dựng $\widehat{ĐB_1z_1} = \delta$, trên $B_1z_1$ dựng $B_1A_1 = R\operatorname{tg}\dfrac{\delta}{2}$ và $B_1B_2 = 2R\operatorname{tg}\dfrac{\delta}{2}$, tại $B_2$ dựng $\widehat{z_1B_2z_2} = \delta$ và tương tự xác định được các điểm $A_2, B_3, \dots, A_{n-1}, B_n$ thì $A_1, A_2, \dots, A_{n-1}$ là những điểm nằm trên cung tròn tâm $O$, bán kính $R$.

## Phương pháp kéo dài dây cung

Chia góc $\Omega = \alpha$ ra làm $n$ phần sao cho $\delta = \dfrac{\Omega}{n}$ khá nhỏ (h. 4). Các tam giác $AOA_1, A_1OA_2, \dots, A_{n-1}OB$ là những tam giác cân bằng nhau và:
$$AA_1 = A_1A_2 = \dots = A_{n-1}B = 2R\sin\frac{\delta}{2} = h.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giao-thong-hinh-4.svg' | relative_url }}" alt="Hình 4 — Phương pháp kéo dài dây cung">
  <figcaption>Hình 4</figcaption>
</figure>

Có $\widehat{ĐAA_1} = \dfrac{1}{2}\widehat{AOA_1} = \dfrac{\delta}{2}$ (góc giữa tiếp tuyến và 1 dây bằng nửa góc ở tâm cùng chắn $\wideparen{AA_1}$), $\widehat{A_1AA_2} = \widehat{A_1A_2A} = \dfrac{1}{2}\widehat{AOA_1} = \dfrac{1}{2}\widehat{A_1OA_2} = \dfrac{\delta}{2}$ (góc nội tiếp chắn $2$ cung $\wideparen{AA_1} = \wideparen{A_1A_2}$).

Ta có $\widehat{A_1AA_2} + \widehat{A_1A_2A} = \widehat{z_1A_1z_2} = \delta$. Từ đó suy ra cách dựng các điểm $A_1, A_2, \dots$ như sau:
Trên $AĐ$ dựng $\widehat{ĐAz_1} = \dfrac{\delta}{2}$ và trên tia $Az_1$ dựng $AA_1 = h = 2R\sin\dfrac{\delta}{2}$. Trên $A_1z_1$ dựng $\widehat{z_1A_1z_2} = \delta$ và trên $A_1z_2$ dựng $A_1A_2 = h$. Cứ như thế ta dựng được các điểm $A_1, A_2, \dots, A_{n-1}$ nằm trên cung tròn cần xác định.

Phương pháp kéo dài dây cung và phương pháp dựng nhiều tiếp tuyến được áp dụng trong trường hợp địa hình phức tạp, bị che khuất nhiều.

Bạn thấy không, như vậy chỉ bằng những kiến thức toán học sơ cấp trong chương trình phổ thông, ta đã giải quyết được một bài toán thực tế đặt ra tưởng chừng không đơn giản.
