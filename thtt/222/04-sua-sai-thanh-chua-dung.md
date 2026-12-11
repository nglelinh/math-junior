---
layout: thtt_article
title: "Sửa sai thành... chưa đúng"
slug: "04-sua-sai-thanh-chua-dung"
section: "Bạn đọc trao đổi ý kiến"
author: "Lê Ngọc Thành Vinh (Năng khiếu Kì Anh, Hà Tĩnh)"
issue: 222
month: "12"
year: 1995
magazine_pages: "10"
pages: "10"
lang: vi
permalink: /thtt/222/04-sua-sai-thanh-chua-dung/
---

Trong bài *"Làm thế nào để dự đoán hình dạng của tập hợp điểm"* đăng trên Tạp chí TH và TT, số 210, tháng 12/1994, tác giả đã phê phán một số tài liệu toán hiện hành về vấn đề hướng dẫn học sinh dự đoán tập hợp điểm. Sau đó tác giả đưa ra cách khắc phục: vẽ ba điểm khác nhau của tập hợp điểm, nếu ba điểm này thẳng hàng thì tập hợp điểm có dạng thẳng...

Cách đoán nhận này cũng chưa chính xác. Tôi xin nêu hai thí dụ:

### Thí dụ 1

Cho đường tròn tâm $O$, đường kính $AB$ cố định và một điểm $C$ chuyển động trên đường tròn. Gọi $H$ là chân đường vuông góc hạ từ $C$ xuống $AB$. Tìm tập hợp $I$, tâm đường tròn nội tiếp tam giác $CHO$.

Tập hợp là bốn cung chứa góc $135^\circ$ vẽ qua các đoạn $AO$ hoặc $OB$, và ta có thể tìm được dễ dàng bộ ba điểm thuộc tập hợp mà cả ba điểm đó thẳng hàng *(xem hình 1)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-11-sua-sai-h1.svg' | relative_url }}" alt="Hình 1 — Bốn cung chứa góc 135 độ trên AO và OB có thể cắt một đường thẳng tại 3 điểm">
  <figcaption>Hình 1</figcaption>
</figure>

### Thí dụ 2

Cho đường tròn $(O)$, dây $AB$ cố định. Tìm tập hợp những điểm $M$ (trong mặt phẳng chứa đường tròn $(O)$) thỏa mãn: $MA \cdot MB = MT^2$ ($MT$ là tiếp tuyến của đường tròn $(O)$).

Lời giải bài toán này được đăng trên báo TH và TT (tháng 11/1966) như sau:

Nếu $Ax$ là tia đối của tia $AB$ và $By$ là tia đối của tia $BA$ thì hai tia $Ax$ và $By$ thuộc tập hợp phải tìm.

Giả sử $M$ không nằm trên đường thẳng $AB$ (hiển nhiên, $M$ nằm ngoài đường tròn $(O)$ để tồn tại tiếp tuyến $MT$ tới đường tròn). Gọi $C$ là giao điểm (khác $B$) của $MB$ với đường tròn $(O)$, thì:
$$MB \cdot MC = MT^2 = MA \cdot MB \Rightarrow MA = MC \Rightarrow \triangle MAC \text{ cân tại } C$$
$$\Rightarrow \widehat{AMB} = \frac{180^\circ - \widehat{ACM}}{2} = \frac{180^\circ - \alpha}{2} = 90^\circ - \frac{\alpha}{2}$$
trong đó $\alpha = \dfrac{1}{2}\widehat{AOB}$ (không đổi) $\Rightarrow M$ thuộc cung $(\omega)$ chứa góc $90^\circ - \dfrac{\alpha}{2}$ vẽ qua đoạn $AB$ (phần ngoài đường tròn $(O)$) *(xem hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-12-sua-sai-h2.svg' | relative_url }}" alt="Hình 2 — Tập hợp điểm M gồm hai tia Ax, By và cung tròn omega">
  <figcaption>Hình 2</figcaption>
</figure>

Như vậy, tập hợp $M$ gồm hai tia $Ax, By$ và cung $(\omega)$. Trên tập hợp này, tồn tại bốn điểm thẳng hàng, cũng tồn tại bốn điểm trong đó có ba điểm không thẳng hàng...

---

Thực ra, việc dự đoán tập hợp không chỉ dừng lại ở cách làm thủ công mà các sách mà bài báo đã nêu, mà phải kết hợp với sự nỗ lực của các thao tác tư duy: nghiên cứu tính đối xứng của tập hợp, tìm các điểm "vô tận" của tập hợp, "dựa vào các phép biến (chính xác) hình"... hi vọng tìm được tương đối về hình dạng của tập hợp cần tìm.
