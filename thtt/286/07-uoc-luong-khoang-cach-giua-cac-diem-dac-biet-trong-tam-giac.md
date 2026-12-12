---
layout: thtt_article
title: "Ước lượng khoảng cách giữa các điểm đặc biệt trong tam giác"
slug: "07-uoc-luong-khoang-cach-giua-cac-diem-dac-biet-trong-tam-giac"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Đinh Thành Trung (Khoa Toán – ĐHKHTN – ĐHQG Hà Nội)"
issue: 286
month: "04"
year: 2001
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/286/07-uoc-luong-khoang-cach-giua-cac-diem-dac-biet-trong-tam-giac/
---

Trong bài báo này, ta sử dụng các kí hiệu quen thuộc $G, H, I, O$ lần lượt là trọng tâm, trực tâm, tâm đường tròn nội tiếp và tâm đường tròn ngoại tiếp của tam giác $ABC$ với ba cạnh $a = BC$, $b = CA$, $c = AB$. Trước hết để phục vụ cho mục đích của bài báo này, đề nghị các bạn giải bài toán sau coi như bài tập nhỏ.

**Bài tập 1.** *Chứng minh rằng trong $\triangle ABC$ bất kì ta có hệ thức sau:*
$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \overrightarrow{0}.$$

Ta sẽ tính các độ dài $OG, OI, HI, IG\dots$ thông qua $a, b, c$ và bán kính $R$ của đường tròn ngoại tiếp $\triangle ABC$, sau đó so sánh các khoảng cách này.

- **Tính $OG$:** Xuất phát từ đẳng thức quen thuộc $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \overrightarrow{0}$, ta sẽ được $3\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}$, bình phương vô hướng hai vế rồi sử dụng hệ thức
  $$2\overrightarrow{OA}\cdot\overrightarrow{OB} = OA^2 + OB^2 - (\overrightarrow{OA} - \overrightarrow{OB})^2 = 2R^2 - c^2$$
  và 2 hệ thức tương tự ta tính được khoảng cách $OG$ là:
  $$OG^2 = R^2 - \frac{a^2 + b^2 + c^2}{9}. \qquad (1)$$

- **Tính $OI$:** Để tính khoảng cách $OI$ ta sẽ sử dụng hệ thức trong bài tập 1, phân tích $\overrightarrow{IA} = \overrightarrow{IO} + \overrightarrow{OA}$, $\overrightarrow{IB} = \overrightarrow{IO} + \overrightarrow{OB}$, $\overrightarrow{IC} = \overrightarrow{IO} + \overrightarrow{OC}$ rồi nhóm lại ta được $(a + b + c)\overrightarrow{OI} = a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC}$. Tiếp tục bình phương vô hướng hai vế và sử dụng phép biến đổi ở trên suy ra:
  $$(a + b + c)^2 OI^2 = R^2(a^2 + b^2 + c^2) + ab(2R^2 - c^2) + bc(2R^2 - a^2) + ca(2R^2 - b^2)$$
  $$\iff OI^2 = R^2 - \frac{abc}{a + b + c}. \qquad (2)$$
  Đến đây để ý rằng với $a, b, c$ là các số dương thì theo bất đẳng thức Cauchy ta có $(a^2 + b^2 + c^2)(a + b + c) \ge 9abc$, chúng ta sẽ thu được:
  $$OG \le OI. \qquad (3)$$

- **Tính $IH$:** Khoảng cách $IH$ cũng có thể tính được nhờ hệ thức ở bài tập 1 theo cách tương tự:
  $$(a + b + c)\overrightarrow{HI} = a\overrightarrow{HA} + b\overrightarrow{HB} + c\overrightarrow{HC}.$$
  Bình phương vô hướng hai vế, biến đổi $2\overrightarrow{HA}\cdot\overrightarrow{HB} = HA^2 + HB^2 - (\overrightarrow{HA} - \overrightarrow{HB})^2$ suy ra:
  $$(a + b + c)^2 HI^2 = (a + b + c)(aHA^2 + bHB^2 + cHC^2) - abc(a + b + c).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-10-uoc-luong-hinh1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với trực tâm H, tâm ngoại tiếp O và trung điểm M">
  <figcaption>Hình 1</figcaption>
</figure>

  Chú ý rằng các độ dài $HA, HB, HC$ có thể tính theo cách sau (Hình 1):
  $$HA^2 = 4OM^2 = 4R^2 - a^2,\quad HB^2 = 4R^2 - b^2,\quad HC^2 = 4R^2 - c^2,$$
  thay vào hệ thức ở trên ta được:
  $$HI^2 = 4R^2 - \frac{a^3 + b^3 + c^3 + abc}{a + b + c}. \qquad (4)$$
  Từ $a^3 + b^3 + c^3 \ge 3abc$ chúng ta có ngay:
  $$HI \le 2OI. \qquad (5)$$
  Đây chính là nội dung một bài toán trong kì thi chọn đội tuyển Olympic Việt Nam năm 1993.

- **So sánh $HI$ và $OG$:** Một câu hỏi đặt ra là giữa $HI$ và $OG$ có mối quan hệ như thế nào? Từ sự chênh lệch hệ số của $R^2$ giữa $HI^2$ và $OG^2$ ta thử so sánh $HI^2$ với $4OG^2$. Ta có:
  $$4OG^2 - HI^2 = \frac{a^3 + b^3 + c^3 + abc}{a + b + c} - \frac{4(a^2 + b^2 + c^2)}{9}.$$
  Phải chăng ta có bất đẳng thức:
  $$\frac{a^3 + b^3 + c^3 + abc}{a + b + c} \ge \frac{4(a^2 + b^2 + c^2)}{9}\,?$$
  Khẳng định trên tương đương với:
  $$5(a^3 + b^3 + c^3) + 9abc \ge 4ab(a + b) + 4bc(b + c) + 4ca(c + a).$$
  Việc kiểm tra tính đúng đắn của bất đẳng thức này không phải là dễ, tuy nhiên nếu bạn bình tĩnh suy xét sẽ thấy nó chỉ là hệ quả của một bất đẳng thức quen thuộc sau mà nếu bạn chưa gặp thì có thể chứng minh lại xem như một bài tập:

  **Bài tập 2.** *Chứng minh rằng với 3 số thực không âm $a, b, c$ ta có bất đẳng thức (Schur):*
  $$a^3 + b^3 + c^3 + 3abc \ge ab(a + b) + bc(b + c) + ca(c + a).$$

  Như vậy ta đã có được điều mong muốn:
  $$HI \le 2OG. \qquad (6)$$
  Từ $(3)$ ta thấy ngay bất đẳng thức $(5)$ chỉ là hệ quả của $(6)$.

- **Tính $IG$:** Đến đây các bạn sẽ thấy còn một đại lượng ta chưa đề cập tới, đó chính là khoảng cách $IG$. Dùng hệ thức của bài tập 1 kết hợp với công thức tính độ dài đường trung tuyến các bạn có thể tìm độ dài $IG$, ở đây tôi muốn đưa ra cách làm khác bằng việc sử dụng hệ thức Stewart cho tam giác $IOH$ (Hình 2):
  $$IH^2\cdot OG + IO^2\cdot HG = IG^2\cdot OH + HG\cdot GO\cdot OH.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-11-uoc-luong-hinh2.svg' | relative_url }}" alt="Hình 2 — Hệ thức Stewart trong tam giác IOH">
  <figcaption>Hình 2</figcaption>
</figure>

  Ta đã biết theo định lí Euler: $OG = \dfrac{1}{3}OH$, $HG = \dfrac{2}{3}OH$, do vậy ta sẽ có:
  $$IG^2 = \frac{1}{3}IH^2 + \frac{2}{3}OI^2 - 2OG^2,$$
  suy ra:
  $$IG^2 = \frac{2}{9}(a^2 + b^2 + c^2) - \frac{a^3 + b^3 + c^3 + 3abc}{3(a + b + c)}.$$
  Trong tam giác ta có bất đẳng thức quen thuộc $a^2 + b^2 + c^2 \le 9R^2$, kết hợp với bất đẳng thức Cauchy $a^3 + b^3 + c^3 \ge 3abc$ ta sẽ có:
  $$IG^2 \le 2R^2 - \frac{2abc}{a + b + c} = 2OI^2 \implies IG \le \sqrt{2}\,OI.$$

Để kết thúc đề nghị các bạn hãy giải bài toán sau:

**Bài tập 3.** *Chứng minh rằng $\triangle ABC$ đều khi và chỉ khi $OH^2 = 5OI^2 + HI^2$.*

Các bạn đã thấy bằng những kiến thức toán học bình thường chúng ta đã tìm được những mối quan hệ tương đối thú vị giữa các khái niệm vốn đã quen thuộc. Tất nhiên sẽ còn nhiều những tính chất như vậy, tôi mong rằng các bạn hãy tiếp tục tìm tòi, khám phá để làm giàu thêm kiến thức toán học của mình.
