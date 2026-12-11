---
layout: thtt_article
title: "Giải phương trình vô tỉ bằng cách dùng các biểu thức liên hợp"
slug: "02-giai-phuong-trinh-vo-ti-bang-cach-dung-cac-bieu-thuc-lien-hop"
section: "Dành cho Trung học cơ sở"
author: "Phạm Bắc Phú"
issue: 333
month: "03"
year: 2005
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/333/02-giai-phuong-trinh-vo-ti-bang-cach-dung-cac-bieu-thuc-lien-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Phạm Bắc Phú (SV lớp CLC K52 Toán, ĐHSP Hà Nội)*

Việc giải phương trình (PT) có từ hai căn thức chứa biến trở lên thường không dễ dàng. Người ta đã đưa ra nhiều cách giải như nâng lên lũy thừa để làm mất căn, đặt căn thức làm ẩn số phụ, sử dụng các hằng đẳng thức phù hợp...

Trong bài này xin giới thiệu một phương pháp khác để giải phương trình vô tỉ đó là sử dụng biểu thức liên hợp. Ta đã biết $(\sqrt{a} + \sqrt{b})(\sqrt{a} - \sqrt{b}) = a - b$ với $a \ge 0, b \ge 0$ trong đó $\sqrt{a} + \sqrt{b}$ và $\sqrt{a} - \sqrt{b}$ là hai biểu thức liên hợp với nhau. Thực chất của phương pháp này là nếu nhân một biểu thức dạng $a \pm \sqrt{b}$ với biểu thức liên hợp mà xuất hiện một nhân tử chung với biểu thức khác của phương trình thì sau khi đặt nhân tử chung ta chuyển về giải phương trình đơn giản hơn.

Xin minh họa bằng các thí dụ dưới đây.

### Thí dụ 1. Giải phương trình

$$\sqrt{4x+1} - \sqrt{3x-2} = \frac{x+3}{5} \qquad (1)$$

**Hướng dẫn giải.** Điều kiện: $4x+1 \ge 0$ và $3x-2 \ge 0$ suy ra $x \ge \frac{2}{3}$. Từ đó $x + 3 > 0$. Nhận xét thấy $(4x+1) - (3x-2) = x+3$ nên nếu nhân cả hai vế của PT (1) với biểu thức liên hợp với vế trái (biểu thức này luôn dương) thì xuất hiện nhân tử chung là $x+3$. Ta có:

$$(1) \Leftrightarrow x + 3 = \frac{x+3}{5}\left(\sqrt{4x+1} + \sqrt{3x-2}\right)$$

$$\Leftrightarrow (x+3)\left(\sqrt{4x+1} + \sqrt{3x-2} - 5\right) = 0$$

$$\Leftrightarrow \sqrt{4x+1} + \sqrt{3x-2} = 5 \quad \text{do } x + 3 > 0.$$

PT cuối cùng có thể giải bằng cách bình phương hai vế hoặc so sánh giá trị của vế trái với $5$ khi $\frac{2}{3} \le x < 2$ và $x > 2$ để tìm thấy nghiệm duy nhất là $x = 2$. Thử lại ta thấy PT (1) có một nghiệm là $x = 2$.

### Thí dụ 2. Giải phương trình

$$\sqrt{12x+13} - \sqrt{4x+13} = \sqrt{x+1} \qquad (2)$$

**Hướng dẫn giải.** Điều kiện: $12x+13 \ge 0$, $4x+13 \ge 0$, $x+1 \ge 0$ suy ra $x \ge -1$. Nhân cả hai vế của PT (2) với biểu thức liên hợp với vế trái (biểu thức này luôn dương) được

$$8x = \sqrt{x+1}\left(\sqrt{12x+13} + \sqrt{4x+13}\right).$$

Từ (2) có $x + 1 = \sqrt{x+1}\left(\sqrt{12x+13} - \sqrt{4x+13}\right)$.

Trừ theo từng vế hai phương trình trên được

$$7x - 1 = 2\sqrt{(x+1)(4x+13)}.$$

Bình phương hai vế rồi giải phương trình ta tìm được nghiệm là $x_1 = 3$ và $x_2 = \frac{-17}{33}$. Thử lại ta thấy $x_2 = \frac{-17}{33}$ không thỏa mãn (2) và PT (2) có nghiệm duy nhất là $x = 3$.

Chú ý rằng PT (2) có thể giải bằng cách bình phương hai vế hoặc chuyển một căn thức ở vế trái sang vế phải rồi bình phương hai vế sau đó đưa về giải PT bậc hai. Tuy nhiên ở đây vẫn nêu cách giải trên để thấy rằng phương pháp dùng biểu thức liên hợp vẫn sử dụng để giải được phương trình dạng $\sqrt{ax+b} - \sqrt{cx+d} = \sqrt{ex+f}$.

### Thí dụ 3. Giải phương trình

$$\sqrt{2x^2+16x+18} + \sqrt{x^2-1} = 2x + 4 \qquad (3)$$

**Hướng dẫn giải.** Điều kiện $2x^2+16x+18 \ge 0$, $x^2-1 \ge 0$ suy ra $x \le -4-\sqrt{7}$, $-4+\sqrt{7} \le x \le -1$, $x \ge 1$.

Nhận thấy rằng

$$(2x+4)^2 - (2x^2+16x+18) = 2(x^2-1),$$

ta viết (3) thành

$$\sqrt{x^2-1} = 2x + 4 - \sqrt{2x^2+16x+18} \qquad (4).$$

Thử thấy $x_1 = 1$ và $x_2 = -1$ là nghiệm của PT (4). Giả sử $x^2 \ne 1$. Nhân cả hai vế của PT (4) với biểu thức liên hợp với vế phải (biểu thức này khác $0$ vì $x^2 \ne 1$) ta được

$$\sqrt{x^2-1}\left(2x + 4 + \sqrt{2x^2+16x+18}\right) = 2x^2 - 2.$$

Từ (4) có

$$\sqrt{x^2-1}\left(2x + 4 - \sqrt{2x^2+16x+18}\right) = x^2 - 1.$$

Cộng theo từng vế hai PT này được

$$4(x+1)\sqrt{x^2-1} = 3(x^2-1)$$

hay

$$(x+1)\left(4\sqrt{x^2-1} - 3x + 3\right) = 0.$$

Từ đó có nghiệm $x_1 = -1$. Tiếp tục giải PT $4\sqrt{x^2-1} = 3x - 3$ bằng cách bình phương hai vế, ta tìm được nghiệm $x_2 = 1$ và $x_3 = -\frac{25}{7}$. Nghiệm $x_3 = -\frac{25}{7}$ không thỏa mãn $3(x-1) \ge 0$ nên bị loại. Thử lại ta thấy PT (3) có hai nghiệm là $x_1 = 1$ và $x_2 = -1$.

### Thí dụ 4. Giải phương trình

$$\sqrt{2x^2-1} + \sqrt{x^2-3x-2} = \sqrt{2x^2+2x+3} + \sqrt{x^2-x+2} \qquad (5)$$

**Hướng dẫn giải.** Điều kiện: Các biểu thức $2x^2+2x+3$ và $x^2-x+2$ luôn luôn dương, hai biểu thức trong căn còn lại không âm dẫn đến

$$x \le -\frac{\sqrt{2}}{2} \quad \text{hoặc} \quad x \ge \frac{3+\sqrt{17}}{2}.$$

Nhận thấy $2x^2-1 - (2x^2+2x+3) = -2(x+2) = x^2-3x-2 - (x^2-x+2)$ nên ta viết PT (5) trong dạng

$$\sqrt{2x^2-1} - \sqrt{2x^2+2x+3} = \sqrt{x^2-x+2} - \sqrt{x^2-3x-2} \qquad (6).$$

Nhân theo từng vế PT trên với biểu thức liên hợp của cả vế trái và vế phải của PT (6) (dễ thấy các biểu thức này đều dương) được:

$$-2(x+2)\left(\sqrt{x^2-x+2} + \sqrt{x^2-3x-2}\right) = 2(x+2)\left(\sqrt{2x^2-1} + \sqrt{2x^2+2x+3}\right) \qquad (7).$$

- Thử thấy $x = -2$ là nghiệm của PT (7) và thỏa mãn điều kiện ban đầu.
- Nếu $x \ne -2$ thì chuyển PT (7) về PT

$$\sqrt{x^2-x+2} + \sqrt{x^2-3x-2} + \sqrt{2x^2-1} + \sqrt{2x^2+2x+3} = 0 \qquad (8).$$

Ta thấy với $x \le -\frac{\sqrt{2}}{2}$ hoặc $x \ge \frac{3+\sqrt{17}}{2}$ thì biểu thức ở vế trái của PT (8) đều không âm và có ít nhất một biểu thức dương nên vế trái của PT (8) dương, do đó PT (8) vô nghiệm.

Vậy $x = -2$ là nghiệm duy nhất của PT (5).

### Thí dụ 5. Giải bất phương trình

$$\sqrt{x^2-3x+2} + \sqrt{x^2-4x+3} \ge 2\sqrt{x^2-5x+4} \qquad (9)$$

**Hướng dẫn giải.** Điều kiện để các biểu thức trong căn không âm dẫn đến $x \le 1$ hoặc $x \ge 4$.

Nhận thấy $x^2-3x+2 - (x^2-5x+4) = 2x - 2 = 2\left(x^2-4x+3 - (x^2-5x+4)\right)$ nên ta viết BPT (9) trong dạng

$$\sqrt{x^2-3x+2} - \sqrt{x^2-5x+4} + \sqrt{x^2-4x+3} - \sqrt{x^2-5x+4} \ge 0.$$

Bất phương trình này tương đương với

$$\frac{2(x-1)}{\sqrt{x^2-3x+2} + \sqrt{x^2-5x+4}} + \frac{x-1}{\sqrt{x^2-4x+3} + \sqrt{x^2-5x+4}} \ge 0$$

(các mẫu thức đều dương).

Suy ra $x - 1 \ge 0$ hay $x \ge 1$. Kết hợp với điều kiện ban đầu ta thấy bất phương trình có nghiệm là $x = 1$ và $x \ge 4$.

### Bài tập tự luyện

Các bạn hãy sử dụng phương pháp dùng biểu thức liên hợp để giải các PT và BPT sau:

1. $\sqrt{2x+1} + \sqrt{2x-3} = \sqrt{x+3} + \sqrt{x-1}$.
2. $2 + \sqrt{3-8x} \ge 6x + \sqrt{4x-1}$.
3. $\sqrt{2x^2+x-1} + \sqrt{3x^2+x-1} = \sqrt{x^2+4x-3} + \sqrt{2x^2+4x-3}$.
4. $\sqrt{(x-n)(x-m+1)} + \sqrt{(x-n)(x-m)} \ge 2\sqrt{(x-n)(x-m-1)}$ với $m, n$ thực.
5. $\sqrt[3]{2-x} + \sqrt{x-1} = 1$.

---

> **Chờ đón cuộc thi dành cho tất cả mọi người: XUÂN RA ĐỀ – HÈ GIẢI ĐÁP**
>
> Bạn chưa làm được các bài trong *Đề ra kì này* vì khó quá? Bạn chưa tham gia thi giải toán bằng máy tính? Bạn vẫn có thể tham gia cuộc thi Vui và Giải trí mới trên THTT. Tất nhiên cả các bạn đã tham gia hai cuộc thi trên vẫn được tham dự. Cuộc thi dành cho tất cả mọi người. *Xuân ra đề – Hè giải đáp* sẽ có 6 câu hỏi đăng trên hai số báo tháng 4/2005 và 5/2005. Nhận bài giải lần lượt trong tháng 5, 6. Đáp án và danh sách các bạn được giải thưởng sẽ đăng trong hai số 337 (tháng 7/2005) và 338 (tháng 8/2005). Mong được các bạn hưởng ứng và thông tin cho nhiều người cùng biết. Bạn nhớ đặt báo tháng 4/2005 để biết thêm chi tiết về cuộc thi. — *THTT*
