---
layout: thtt_article
title: "Giải bài kì trước (Kỳ 584 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-584"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 588
month: 6
year: 2026
magazine_pages: "22–30"
pages: "22–30"
lang: vi
permalink: /thtt/588/giai-bai-ky-truoc-584/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/584 (Lớp 6)

*Cho $$340$$ số tự nhiên $$1; 3; 5; 7; \dots; 677; 679$$. Hãy tìm số nguyên dương $$n$$ nhỏ nhất sao cho lấy $$n$$ số phân biệt từ $$340$$ số này luôn tìm được hai số $$a, b$$ sao cho $$a + b + 2024$$ là số chính phương?*

**Lời giải.** Giả sử lấy $$n$$ số phân biệt từ $$340$$ số $$1; 3; 5; 7; \dots; 677; 679$$ ta tìm được hai số lẻ $$a, b$$ mà $$a < b$$ để $$a + b + 2024$$ là số chính phương, gọi số đó là $$c^2$$. Nói riêng với $$b = 679$$ cũng thỏa mãn, còn $$a \ge 1$$, lúc đó có:

$$c^2 = 2024 + 679 + a \ge 2024 + 680 = 2704 = 52^2.$$

Ta luôn tìm được cặp số lẻ $$a, b$$ phân biệt thỏa mãn $$a + b = 680$$ trong dãy số $$1; 3; 5; 7; \dots; 677; 679$$, đó là $$170$$ cặp số dạng $$\{1; 679\}, \{3; 677\}, \{5; 675\}, \{7; 673\}, \dots, \{337; 343\}, \{339; 341\}$$.

Nếu lấy hai số $$a, b$$ trong tập hợp gồm $$170$$ số là $$1; 677; 5; 673; 9; \dots; 337; 341$$ thì do mỗi số trong tập hợp này đều chia cho $$4$$ dư $$1$$, do đó $$a + b$$ chia cho $$4$$ dư $$2$$, suy ra $$a + b + 2024$$ chia cho $$4$$ dư $$2$$, nên $$a + b + 2024$$ không thể là số chính phương.

Nếu lấy $$171$$ số thì chắc chắn có hai số thuộc cùng một cặp số nêu trên, lúc đó $$a + b = 680$$ nên $$a + b + 2024 = 2024 + 680 = 2704 = 52^2$$ là số chính phương. Vậy số nguyên dương $$n$$ nhỏ nhất cần tìm là $$n = 171$$.

*Nhận xét (Nguyễn Việt Hải):* Chỉ có một bạn giải được bài này là Trương Đình Quốc Anh (7E, THCS Lý Nhật Quang, Đô Lương, Nghệ An).

## Bài T2/584

*Tìm các cặp số tự nhiên $$(x; y)$$ thỏa mãn $$x^3 = 3^y + 2194$$.*

**Lời giải.** Đặt $$x^3 = 3^y + 2194 \quad (1)$$. Khi đó ta có các trường hợp sau:
- $$y = 0 \Rightarrow x^3 = 3^0 + 2194 \Leftrightarrow x^3 = 2195$$. Không tồn tại số tự nhiên $$x$$ thỏa mãn.
- $$y = 1 \Rightarrow x^3 = 3^1 + 2194 \Leftrightarrow x^3 = 2197 \Leftrightarrow x^3 = 13^3 \Leftrightarrow x = 13$$ (thỏa mãn).
- $$y \ge 2 \Rightarrow x^3 = 3^y + 2194 = 9 \cdot 3^{y-2} + 243 \cdot 9 + 7$$. Suy ra $$3^y + 2194$$ chia cho $$9$$ dư $$7$$; mà $$x^3$$ chia cho $$9$$ dư $$0$$ hoặc $$1$$ hoặc $$8$$. Điều này vô lí.

Vậy phương trình đã cho chỉ có một nghiệm tự nhiên là $$(x; y) = (13; 1)$$.

*Nhận xét (Trần Thị Kim Thanh):* Tuyên dương các bạn lớp 6, 7 có lời giải tốt từ TP. Hồ Chí Minh, Hà Nội, Nghệ An và Cộng hòa Áo.

## Bài T3/584

*Cho dãy số $$1, 2, \dots, 9n$$, trong đó $$n$$ là số nguyên dương lớn hơn $$1$$. Hãy chia dãy đó thành $$9$$ nhóm sao cho mỗi nhóm có đúng $$n$$ số hạng có tổng bằng nhau.*

**Lời giải.** Ta có $$1 + 2 + 3 + \dots + 9n = \dfrac{9n(9n + 1)}{2}$$. Vì chia dãy số đó thành $$9$$ nhóm sao cho mỗi nhóm có đúng $$n$$ số hạng có tổng bằng nhau nên mỗi nhóm có tổng là $$S = \dfrac{9n(9n + 1)}{2} : 9 = \dfrac{n(9n + 1)}{2}$$.

Ta chỉ ra cách chia dãy số đã cho thành $$9$$ nhóm như sau:

- **TH1:** $$n = 2k$$, với $$k$$ là số nguyên dương. Ta chia $$18k$$ số $$1, 2, 3, \dots, 9k, 9k + 1, \dots, 18k - 1, 18k$$ thành $$9k$$ bộ số và mỗi bộ có $$2$$ số như sau: $$(1; 18k), (2; 18k - 1), \dots, (9k; 9k + 1)$$. Ta có $$1 + 18k = 2 + (18k - 1) = \dots = 9k + (9k + 1) = 18k + 1 = 9n + 1$$. Ta chia $$9k$$ bộ số trên thành $$9$$ nhóm tùy ý, mỗi nhóm có $$k$$ bộ số ở trên, khi đó mỗi nhóm có $$2k = n$$ số hạng và đều có tổng bằng $$k(9n + 1) = \dfrac{n(9n + 1)}{2}$$.
- **TH2:** $$n$$ là số lẻ. Khi đó $$n$$ lẻ và $$n \ge 3$$.
  - Xét $$n = 3$$, khi đó có $$27$$ số là $$1, 2, 3, \dots, 27$$ được chia thành $$9$$ nhóm số, mỗi nhóm có $$3$$ số có tổng bằng $$\dfrac{3(9 \cdot 3 + 1)}{2} = 42$$ như sau:

$$1 + 14 + 27 = 2 + 15 + 25 = 3 + 16 + 23 = 4 + 17 + 21 = 5 + 18 + 19 = 6 + 10 + 26 = 7 + 11 + 24 = 8 + 12 + 22 = 9 + 13 + 20.$$

  - Xét $$n > 3$$, khi đó ta chia $$9n$$ số $$1, 2, 3, \dots, 9n$$ thành hai nhóm:
    - Nhóm 1: có $$27$$ số là $$1, 2, 3, \dots, 27$$ được chia thành $$9$$ nhóm số như trên.
    - Nhóm 2: có $$9n - 27$$ số là $$28, 29, \dots, 9n$$. Đặt $$n - 3 = 2m$$ ($$m \in \mathbb{N}^*$$) thì $$9n - 27 = 18m$$. Ta chia $$18m$$ số $$28, 29, \dots, 18m + 27$$ thành $$9m$$ nhóm, mỗi nhóm $$2$$ số hạng: $$(28; 18m + 27), (29; 18m + 26), \dots, (9m + 27; 9m + 28)$$. Mỗi cặp có tổng bằng $$18m + 55 = 9n + 28$$. Chia $$9m$$ cặp thành $$9$$ nhóm, mỗi nhóm $$m$$ cặp (gồm $$2m = n - 3$$ số hạng) có tổng $$\dfrac{(9n + 28)(n - 3)}{2}$$.
  - Ghép một bộ trong nhóm 1 với một bộ trong nhóm 2 ta được $$9$$ nhóm, mỗi nhóm $$n$$ số hạng có tổng:

$$\frac{(9n + 28)(n - 3)}{2} + 42 = \frac{9n^2 - 27n + 28n - 84 + 84}{2} = \frac{n(9n + 1)}{2}.$$

*Nhận xét (Trịnh Hoài Dương):* Tuyên dương các bạn có lời giải tốt từ Lâm Đồng, Nghệ An và Thanh Hóa.

## Bài T4/584

*Cho tứ giác nội tiếp $$ABCD$$ có $$\widehat{B} + \widehat{C} = 90^\circ$$ và $$AD^3 = AB \cdot BC \cdot CD$$. Chứng minh rằng đường tròn đường kính $$AD$$ tiếp xúc với đường thẳng $$BC$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/584">
</figure>

Gọi $$E$$ là giao điểm của $$BA$$ và $$CD$$. Từ giả thiết ta có $$\widehat{BEC} = 90^\circ$$. Hạ $$EH \perp BC$$ tại $$H$$, $$HF \perp BE$$ tại $$F$$, $$HG \perp CE$$ tại $$G$$. Ta sẽ chứng minh $$A \equiv F$$ và $$D \equiv G$$.

Thật vậy, nếu $$A \not\equiv F$$, không giảm tính tổng quát, giả sử $$F$$ nằm giữa $$A, B$$. Trường hợp còn lại hoàn toàn tương tự.

Dễ thấy $$HGEF$$ là hình chữ nhật, ta có $$\widehat{EFG} = \widehat{BEH} = \widehat{BCE} \quad (1)$$. Mặt khác, do tứ giác $$ABCD$$ nội tiếp nên $$\widehat{EAD} = \widehat{BCE} \quad (2)$$. Từ (1) và (2) suy ra $$\widehat{EFG} = \widehat{EAD}$$, do đó $$AD \parallel FG$$.

Do $$F$$ nằm giữa $$A, B$$ nên $$G$$ nằm giữa $$C, D$$, từ đó $$BF < BA$$, $$CG < CD$$, $$AD < FG$$.

Áp dụng các hệ thức trong tam giác vuông ta có:

$$EH^4 = BH^2 \cdot CH^2 = BF \cdot BE \cdot CG \cdot CE = BF \cdot CG \cdot EH \cdot BC.$$

Dẫn tới $$EH^3 = BF \cdot CG \cdot BC$$, mà $$EH = FG$$, suy ra:

$$AD^3 < FG^3 = BF \cdot CG \cdot BC < BA \cdot CD \cdot BC = AD^3.$$

Mâu thuẫn trên là do ta giả sử $$F$$ nằm giữa $$A, B$$. Vậy $$A \equiv F$$ và $$D \equiv G$$. Từ đó hiển nhiên đường tròn đường kính $$AD$$ tiếp xúc với $$BC$$ tại $$H$$.

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương bạn Hồ Đại Việt (Lâm Đồng) và bạn Andrea Fanchini (Cantù, Italy — giải bằng tọa độ trọng tâm).

## Bài T5/584

*Đặt $$S = \dfrac{2!}{1!\cdot 3!} + \dfrac{3!}{2!\cdot 4!} + \dfrac{4!}{3!\cdot 5!} + \dots + \dfrac{2025!}{2024!\cdot 2026!}$$. Chứng minh rằng phương trình $$x^2 - x + S^2 = 0$$ có hai nghiệm $$x_1, x_2$$ khác $$\dfrac{1}{2}$$ và $$0 < x_1 < x_2 < 1$$.*

**Lời giải.** Trước hết, chứng minh rằng với $$n$$ là số tự nhiên lớn hơn $$1$$ thì:

$$\frac{n!}{(n - 1)!(n + 1)!} = \frac{1}{n!} - \frac{1}{(n + 1)!} \quad (*).$$

Thật vậy, ta có:

$$\frac{n!}{(n - 1)!(n + 1)!} = \frac{n}{(n + 1)!} = \frac{(n + 1) - 1}{(n + 1)!} = \frac{n + 1}{(n + 1)!} - \frac{1}{(n + 1)!} = \frac{1}{n!} - \frac{1}{(n + 1)!} \quad (\text{đpcm}).$$

Áp dụng $$(*)$$ với $$n$$ bằng $$2, 3, 4, \dots, 2025$$, ta được:

$$S = \left(\frac{1}{2!} - \frac{1}{3!}\right) + \left(\frac{1}{3!} - \frac{1}{4!}\right) + \dots + \left(\frac{1}{2025!} - \frac{1}{2026!}\right) = \frac{1}{2} - \frac{1}{2026!}.$$

Suy ra $$0 < S < \dfrac{1}{2} \Rightarrow 0 < S^2 < \dfrac{1}{4}$$.

- **Cách 1.** PT $$x^2 - x + S^2 = 0 \quad (**)$$ có $$\Delta = 1 - 4S^2$$. Vì $$0 < S^2 < \dfrac{1}{4}$$ nên $$\Delta > 0$$. Do đó PT $$(**)$$ có hai nghiệm phân biệt $$x_1, x_2$$, giả sử $$x_1 < x_2$$. Theo hệ thức Viète, ta có $$x_1 + x_2 = 1$$ và $$x_1 x_2 = S^2$$. Từ đó suy ra $$0 < x_1 < x_2 < 1$$; $$x_1 < \dfrac{1}{2}$$; $$x_2 > \dfrac{1}{2}$$.
- **Cách 2.** Ta có $$x^2 - x + S^2 = 0 \Leftrightarrow \left(x - \dfrac{1}{2}\right)^2 = \dfrac{1}{4} - S^2$$. Đặt $$\dfrac{1}{4} - S^2 = a^2$$ ($$0 < a < \dfrac{1}{2}$$), PT trở thành $$\left(x - \dfrac{1}{2} - a\right)\left(x - \dfrac{1}{2} + a\right) = 0$$, có hai nghiệm phân biệt $$x_1 = \dfrac{1}{2} - a$$ và $$x_2 = \dfrac{1}{2} + a$$ thỏa mãn $$0 < x_1 < \dfrac{1}{2} < x_2 < 1$$ (đpcm).

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương các bạn có lời giải tốt từ Phú Thọ, Hải Phòng, Nghệ An, Thanh Hóa, Hà Tĩnh, Vĩnh Long, Lâm Đồng, TP. Hồ Chí Minh và Cộng hòa Áo.

## Bài T6/584

*Tìm ba nghiệm số thực đúng của phương trình $$x^3 - 3u^2 x + u^3 = 0 \quad (1)$$ với $$u$$ là số thực khác $$0$$ cho trước.*

**Cách giải (của tất cả các bạn).** Vì $$u \ne 0$$ nên ta có:

$$(1) \Leftrightarrow \left(\frac{x}{u}\right)^3 - 3\left(\frac{x}{u}\right) + 1 = 0 \quad (2).$$

Đặt $$t = \dfrac{x}{u}$$. Khi ấy (2) trở thành $$t^3 - 3t + 1 = 0 \quad (3)$$.

Xét $$y = f(t) = t^3 - 3t + 1$$. Ta có $$y' = f'(t) = 3t^2 - 3 = 0 \Leftrightarrow t = \pm 1$$. Vậy $$y_{\max} = y(-1) = 3 = y(2)$$ và $$y_{\min} = y(1) = -1 = y(-2)$$. Vậy (3) có $$3$$ nghiệm phân biệt $$-2 < t_3 < 0 < t_2 < t_1 < 2$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/figures/art07-fig02.svg' | relative_url }}" alt="Đồ thị hàm số y = t^3 - 3t + 1">
</figure>

Đặt $$t = 2\cos\alpha$$. Khi ấy (3) trở thành:

$$8\cos^3\alpha - 6\cos\alpha + 1 = 0 \Leftrightarrow 4\cos^3\alpha - 3\cos\alpha = -\frac{1}{2} \Leftrightarrow \cos 3\alpha = \cos\frac{2\pi}{3} \Leftrightarrow 3\alpha = \pm \frac{2\pi}{3} + 2k\pi \Leftrightarrow \alpha = \pm \frac{2\pi}{9} + \frac{2k\pi}{3}.$$

Với $$t = 2\cos\alpha$$ thì:

$$t_1 = 2\cos\frac{2\pi}{9}; \quad t_2 = 2\cos\frac{8\pi}{9}; \quad t_3 = 2\cos\frac{14\pi}{9};$$

$$x_1 = t_1 u = 2u\cos\frac{2\pi}{9}; \quad x_2 = t_2 u = 2u\cos\frac{8\pi}{9}; \quad x_3 = t_3 u = 2u\cos\frac{14\pi}{9}.$$

*Nhận xét (Tạ Duy Phượng):* Bài tương đối dễ nên nhiều bạn tham gia giải đúng từ An Giang, Đà Nẵng, Hà Nội, Hà Tĩnh, Hưng Yên, Lào Cai, Lâm Đồng, Quảng Trị, Tây Ninh, Thanh Hóa, TP. Hồ Chí Minh và Vĩnh Long.

## Bài T7/584

*Tìm giá trị của tham số $$m$$ để phương trình $$3^{(x-1)^2} + 3^{(x-3)^2} = mx(4 - x)$$ có nghiệm duy nhất.*

**Lời giải.** Ký hiệu $$3^{(x-1)^2} + 3^{(x-3)^2} = x(4 - x)m \quad (1)$$.

- **Điều kiện cần:** Giả sử $$x_0$$ là một nghiệm của PT (1). Khi đó $$3^{(1 - x_0)^2} + 3^{(3 - x_0)^2} = x_0(4 - x_0)m$$. Thay $$x_0$$ bởi $$4 - x_0$$ vào PT (1) ta có $$3^{(3 - x_0)^2} + 3^{(1 - x_0)^2} = (4 - x_0)x_0 m$$. Do đó nếu $$x_0$$ là một nghiệm của PT (1) thì $$4 - x_0$$ cũng là nghiệm của PT (1). Vậy để (1) có nghiệm duy nhất thì $$x_0 = 4 - x_0 \Leftrightarrow x_0 = 2$$. Thay $$x_0 = 2$$ vào (1) ta được $$3^{(2-1)^2} + 3^{(2-3)^2} = 2(4 - 2)m \Leftrightarrow 6 = 4m \Leftrightarrow m = \dfrac{3}{2}$$.
- **Điều kiện đủ:** Với $$m = \dfrac{3}{2}$$ thì PT (1) trở thành $$3^{(x-1)^2} + 3^{(x-3)^2} = \dfrac{3}{2}x(4 - x) \quad (2)$$. Theo BĐT Cauchy ta có:

$$3^{(x-1)^2} + 3^{(x-3)^2} \ge 2\sqrt{3^{(x-1)^2} \cdot 3^{(x-3)^2}} = 2\sqrt{3^{(x-1)^2 + (x-3)^2}} = 2\sqrt{3^{2(x-2)^2 + 2}} \ge 2\sqrt{3^2} = 6.$$

Kết hợp với (2) ta có $$\dfrac{3}{2}x(4 - x) \ge 6 \Leftrightarrow x(4 - x) \ge 4 \Leftrightarrow x^2 - 4x + 4 \le 0 \Leftrightarrow (x - 2)^2 \le 0 \Rightarrow x = 2$$. Vậy với $$m = \dfrac{3}{2}$$ thì PT (1) có nghiệm duy nhất $$x = 2$$.

**Kết luận:** $$m = \dfrac{3}{2}$$.

*Nhận xét (Trần Hữu Nam):* Lưu ý kiểm tra đủ cả điều kiện cần và điều kiện đủ. Tuyên dương các bạn có lời giải đúng từ Hưng Yên, Phú Thọ, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, TP. Hồ Chí Minh và Vĩnh Long.

## Bài T8/584

*Cho tam giác $$ABC$$ với $$AB = c, BC = a, CA = b$$ và $$P$$ là một điểm bất kỳ bên trong tam giác. Kí hiệu $$R_a, R_b, R_c$$ và $$S_a, S_b, S_c$$ tương ứng là bán kính đường tròn ngoại tiếp và diện tích của các tam giác $$BPC, CPA, APB$$. Chứng minh rằng $$R_a S_a + R_b S_b + R_c S_c \ge \dfrac{abc}{4}$$.*

**Lời giải.**

- **Cách 1.** Xuất phát từ $$(x\overrightarrow{PA} + y\overrightarrow{PB} + z\overrightarrow{PC})^2 \ge 0$$, khai triển ta được:

$$x^2 PA^2 + y^2 PB^2 + z^2 PC^2 + 2xy\overrightarrow{PA} \cdot \overrightarrow{PB} + 2yz\overrightarrow{PB} \cdot \overrightarrow{PC} + 2zx\overrightarrow{PC} \cdot \overrightarrow{PA} \ge 0.$$

Chú ý rằng $$2\overrightarrow{PA} \cdot \overrightarrow{PB} = PA^2 + PB^2 - AB^2$$, $$2\overrightarrow{PB} \cdot \overrightarrow{PC} = PB^2 + PC^2 - BC^2$$, $$2\overrightarrow{PC} \cdot \overrightarrow{PA} = PC^2 + PA^2 - CA^2$$. Do đó:

$$(x + y + z)(x PA^2 + y PB^2 + z PC^2) \ge a^2 yz + b^2 zx + c^2 xy.$$

Từ đây ta cho $$x = \dfrac{a}{PA}, y = \dfrac{b}{PB}, z = \dfrac{c}{PC}$$ thì thu được:

$$\left(\frac{a}{PA} + \frac{b}{PB} + \frac{c}{PC}\right)(a \cdot PA + b \cdot PB + c \cdot PC) \ge abc\left(\frac{a}{PB \cdot PC} + \frac{b}{PC \cdot PA} + \frac{c}{PA \cdot PB}\right).$$

Điều này tương đương $$a \cdot PB \cdot PC + b \cdot PC \cdot PA + c \cdot PA \cdot PB \ge abc$$. Trở lại bài toán chính, sử dụng công thức $$4R_a S_a = BC \cdot PB \cdot PC$$, ta có:

$$4(R_a S_a + R_b S_b + R_c S_c) = a \cdot PB \cdot PC + b \cdot PC \cdot PA + c \cdot PA \cdot PB \ge abc$$

như yêu cầu.

- **Cách 2 (dựa theo bạn Vũ Duy Mạnh, 10T1, THPT chuyên Lam Sơn, Thanh Hóa).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ Cách 2 giải Bài T8/584">
</figure>

Bất đẳng thức cần chứng minh tương đương $$PB \cdot PC \cdot BC + PC \cdot PA \cdot AC + PA \cdot PB \cdot AB \ge AB \cdot BC \cdot CA$$. Vẽ các hình bình hành $$PCBD$$ và $$APDE$$. Như vậy $$ACBE$$ cũng là hình bình hành. Áp dụng bất đẳng thức Ptolemy cho tứ giác $$ABDE$$ ta có:

$$AB \cdot DE + BD \cdot AE \ge AD \cdot BE \Leftrightarrow AB \cdot PA + PC \cdot BC \ge AD \cdot CA \quad (1).$$

Tương tự, đối với tứ giác $$APBD$$:

$$AD \cdot PB + PA \cdot DB \ge AB \cdot DP \Leftrightarrow AD \cdot PB + PA \cdot PC \ge AB \cdot BC \quad (2).$$

Từ (1) và (2) suy ra:

$$PA \cdot PB \cdot AB + PB \cdot PC \cdot BC + PC \cdot PA \cdot CA \ge AD \cdot CA \cdot PB + PC \cdot PA \cdot CA = CA(AD \cdot PB + PC \cdot PA) \ge AB \cdot BC \cdot CA.$$

Đẳng thức xảy ra $$\Leftrightarrow$$ các tứ giác $$ABDE$$ và $$APBD$$ nội tiếp $$\Leftrightarrow P$$ là trực tâm tam giác $$ABC$$.

*Nhận xét (Nguyễn Văn Linh):* Tuyên dương các bạn có lời giải tốt từ Thanh Hóa, Nghệ An, Quảng Trị, Hưng Yên, TP. Hồ Chí Minh và Hà Tĩnh.

## Bài T9/584

*Cho $$x, y, z$$ là các số thực thỏa mãn $$x^2 + y^2 + z^2 = \dfrac{3}{4}(xy + yz + zx + 1)$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$P = (x^3 + y^3 + z^3)(x^3 y^3 + y^3 z^3 + z^3 x^3)$$.*

**Lời giải.** Ta có:

$$\lvert P \rvert = \lvert (x^3 + y^3)(y^3 + z^3)(z^3 + x^3) + x^3 y^3 z^3 \rvert \le \lvert (x^3 + y^3)(y^3 + z^3)(z^3 + x^3) \rvert + \lvert x^3 y^3 z^3 \rvert$$

và

$$\lvert (x^3 + y^3)(y^3 + z^3)(z^3 + x^3) \rvert = \lvert (x + y)(y + z)(z + x) \rvert \cdot (x^2 + y^2 - xy)(y^2 + z^2 - yz)(z^2 + x^2 - zx).$$

Từ giả thiết suy ra $$x^2 + y^2 + z^2 = \dfrac{3}{4}(xy + yz + zx + 1) \le \dfrac{3}{4}(x^2 + y^2 + z^2 + 1)$$ hay $$x^2 + y^2 + z^2 \le 3$$. Do đó $$3\sqrt[3]{x^2 y^2 z^2} \le x^2 + y^2 + z^2 \le 3$$, suy ra $$x^2 y^2 z^2 \le 1$$ hay $$\lvert xyz \rvert \le 1 \quad (1)$$.

Áp dụng BĐT Bunyakovsky ta có:

$$(\lvert x + y \rvert + \lvert y + z \rvert + \lvert z + x \rvert)^2 \le 3[(x + y)^2 + (y + z)^2 + (z + x)^2] = 6(x^2 + y^2 + z^2) + 6(xy + yz + zx) \le 36.$$

Suy ra $$\lvert x + y \rvert + \lvert y + z \rvert + \lvert z + x \rvert \le 6$$. Áp dụng BĐT Cauchy ta có:

$$\lvert (x + y)(y + z)(z + x) \rvert \le \left(\frac{\lvert x + y \rvert + \lvert y + z \rvert + \lvert z + x \rvert}{3}\right)^3 \le 8 \quad (2).$$

Mặt khác cũng từ giả thiết ta có $$2x^2 + 2y^2 + 2z^2 - xy - yz - zx = 3 - (x - y)^2 - (y - z)^2 - (z - x)^2 \le 3$$. Áp dụng BĐT Cauchy ta có:

$$(x^2 + y^2 - xy)(y^2 + z^2 - yz)(z^2 + x^2 - zx) \le \left(\frac{2x^2 + 2y^2 + 2z^2 - xy - yz - zx}{3}\right)^3 \le 1 \quad (3).$$

Từ (1), (2) và (3) suy ra $$\lvert P \rvert \le 8 + 1 = 9$$ hay $$-9 \le P \le 9$$.
- Với $$x = y = z = 1$$ thì $$P = 9$$.
- Với $$x = y = z = -1$$ thì $$P = -9$$.

Vậy $$\max P = 9$$ và $$\min P = -9$$.

*Nhận xét (Hoàng Ngọc Minh):* Bài toán khó, chỉ có duy nhất một bạn giải đúng nhưng quên ghi tên và địa chỉ.

## Bài T10/584

*Cho dãy số $$(a_n), n = 0, 1, 2, \dots$$ thỏa mãn $$a_0 \ge 2$$; $$a_{n+1} = a_n^2 - a_n + 1, \forall n \ge 0$$.*

a) *Đặt $$S_n = \dfrac{1}{a_0} + \dfrac{1}{a_1} + \dots + \dfrac{1}{a_n}, \forall n \ge 0$$. Chứng minh rằng dãy $$(S_n)$$ có giới hạn hữu hạn khi $$n$$ dần đến vô cùng và tính giới hạn đó.*

b) *Chứng minh rằng $$\log_{a_0}(a_n - 1) \cdot \log_{a_1}(a_n - 1) \cdots \log_{a_{n-1}}(a_n - 1) \ge n^n, \forall n \ge 1$$.*

**Lời giải (theo đa số các bạn).**

a) Từ dãy đã cho ta có $$a_{n+1} = a_n + (a_n - 1)^2 \ge a_n, \forall n$$. Do đó $$(a_n)$$ là dãy không giảm. Nếu dãy $$(a_n)$$ bị chặn trên thì tồn tại $$\lim_{n \to \infty} a_n = l$$ ($$l$$ hữu hạn, $$l \ge 2$$). Chuyển qua giới hạn thu được $$l = l^2 - l + 1 \Rightarrow l = 1$$, mâu thuẫn với $$l \ge 2$$. Chứng tỏ $$\lim_{n \to \infty} a_n = \infty$$.

Biến đổi $$a_{n+1} - 1 = a_n(a_n - 1) \Rightarrow \dfrac{1}{a_{n+1} - 1} = \dfrac{1}{a_n - 1} - \dfrac{1}{a_n}$$, hay $$\dfrac{1}{a_n} = \dfrac{1}{a_n - 1} - \dfrac{1}{a_{n+1} - 1}$$. Từ đây suy ra:

$$S_n = \sum_{i=0}^{n} \frac{1}{a_i} = \sum_{i=0}^{n} \left(\frac{1}{a_i - 1} - \frac{1}{a_{i+1} - 1}\right) = \frac{1}{a_0 - 1} - \frac{1}{a_{n+1} - 1}.$$

Do đó $$\lim_{n \to \infty} S_n = \lim_{n \to \infty} \left(\dfrac{1}{a_0 - 1} - \dfrac{1}{a_{n+1} - 1}\right) = \dfrac{1}{a_0 - 1}$$.

b) Từ phần trước chúng ta có $$a_n = \dfrac{a_{n+1} - 1}{a_n - 1}$$. Suy ra:

$$a_0 a_1 \cdots a_{n-1} = \frac{a_1 - 1}{a_0 - 1} \cdot \frac{a_2 - 1}{a_1 - 1} \cdots \frac{a_n - 1}{a_{n-1} - 1} = \frac{a_n - 1}{a_0 - 1}.$$

Lấy lôgarit hai vế:

$$\log(a_n - 1) = \log a_0 + \log a_1 + \dots + \log a_{n-1} + \log(a_0 - 1) \ge \log a_0 + \log a_1 + \dots + \log a_{n-1} \ge n\sqrt[n]{\log a_0 \cdot \log a_1 \cdots \log a_{n-1}}.$$

Hệ quả là $$\dfrac{(\log(a_n - 1))^n}{\log a_0 \cdot \log a_1 \cdots \log a_{n-1}} \ge n^n$$, tương đương với kết quả cần chứng minh.

*Nhận xét (Nguyễn Việt Hùng):* Tuyên dương các bạn có lời giải đúng từ Nghệ An, Hà Tĩnh, Lào Cai, Đà Nẵng, Lâm Đồng, Hưng Yên, Vĩnh Long, Tây Ninh và An Giang.

## Bài T11/584

*Tìm tất cả các hàm số $$f: \mathbb{R} \to \mathbb{R}$$ thỏa mãn $$f(x - f(y) - y) = 3f(x), \forall x, y \in \mathbb{R} \quad (1)$$.*

**Lời giải (theo đa số các bạn).** Giả sử $$f(t)$$ thỏa mãn (1).

Thay $$y = x$$ vào (1) ta được $$f(-f(x)) = 3f(x), \forall x \in \mathbb{R} \quad (2)$$.

Thay $$y$$ bởi $$-f(y)$$ vào (1), ta được $$f(x - f(-f(y)) + f(y)) = 3f(x), \forall x, y \in \mathbb{R}$$. Kết hợp với (2) ta thu được:

$$f(x - 3f(y) + f(y)) = 3f(x) \Leftrightarrow f(x - 2f(y)) = 3f(x), \quad \forall x, y \in \mathbb{R} \quad (3).$$

Thay tiếp $$x$$ bởi $$x - 2f(y)$$, ta thu được $$f(x - 4f(y)) = 3f(x - 2f(y)) = 9f(x)$$. Tương tự, thay tiếp $$x$$ bởi $$x - 2f(y)$$, ta thu được:

$$f(x - 6f(y)) = 27f(x), \quad \forall x, y \in \mathbb{R} \quad (4).$$

Từ (3) thay $$y$$ bởi $$-f(y)$$ và sử dụng (2), ta được:

$$f(x - 6f(y)) = 3f(x), \quad \forall x, y \in \mathbb{R} \quad (5).$$

Từ (4) và (5) suy ra $$27f(x) = 3f(x), \forall x \in \mathbb{R}$$ hay $$f(x) \equiv 0$$. Thử lại thấy $$f(t) \equiv 0$$ thỏa mãn điều kiện bài ra.

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương các bạn có lời giải đúng từ An Giang, Bình Phước, Hà Tĩnh, Tây Ninh và Vĩnh Long.

## Bài T12/584

*Cho tam giác nhọn $$ABC$$. Điểm $$M$$ thay đổi trong tam giác. $$H, K, L$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên $$BC, CA, AB$$. Tìm quỹ tích những điểm $$M$$ sao cho $$BH + CK + AL = CH + AK + BL$$.*

**Lời giải.** Ta cần có một bổ đề: *Cho điểm $$O$$ cố định, vectơ $$\overrightarrow{a} \ne \overrightarrow{0}$$ xác định và số thực $$k$$ không đổi. Khi đó quỹ tích những điểm $$M$$ sao cho $$\overrightarrow{OM} \cdot \overrightarrow{a} = k$$ là một đường thẳng.*

Gọi $$\overrightarrow{e_a} = \dfrac{\overrightarrow{BC}}{BC}$$; $$\overrightarrow{e_b} = \dfrac{\overrightarrow{CA}}{CA}$$; $$\overrightarrow{e_c} = \dfrac{\overrightarrow{AB}}{AB}$$ theo thứ tự là vectơ định hướng của các đường thẳng $$BC, CA, AB$$; $$X, Y, Z$$ theo thứ tự là trung điểm của $$BC, CA, AB$$.

Chú ý rằng $$OX, OY, OZ$$ theo thứ tự vuông góc với $$\overrightarrow{e_a}, \overrightarrow{e_b}, \overrightarrow{e_c}$$, các điều kiện sau tương đương:

1. $$BH + CK + AL = CH + AK + BL$$
2. $$\overline{BH} + \overline{CK} + \overline{AL} = -\overline{CH} - \overline{AK} - \overline{BL}$$
3. $$\overline{BH} + \overline{CK} + \overline{AL} + \overline{CH} + \overline{AK} + \overline{BL} = 0$$
4. $$\overrightarrow{BM} \cdot \overrightarrow{e_a} + \overrightarrow{CM} \cdot \overrightarrow{e_b} + \overrightarrow{AM} \cdot \overrightarrow{e_c} + \overrightarrow{CM} \cdot \overrightarrow{e_a} + \overrightarrow{AM} \cdot \overrightarrow{e_b} + \overrightarrow{BM} \cdot \overrightarrow{e_c} = 0$$
5. $$(\overrightarrow{BM} + \overrightarrow{CM}) \cdot \overrightarrow{e_a} + (\overrightarrow{CM} + \overrightarrow{AM}) \cdot \overrightarrow{e_b} + (\overrightarrow{AM} + \overrightarrow{BM}) \cdot \overrightarrow{e_c} = 0$$
6. $$\overrightarrow{XM} \cdot \overrightarrow{e_a} + \overrightarrow{YM} \cdot \overrightarrow{e_b} + \overrightarrow{ZM} \cdot \overrightarrow{e_c} = 0$$
7. $$(\overrightarrow{XO} + \overrightarrow{OM}) \cdot \overrightarrow{e_a} + (\overrightarrow{YO} + \overrightarrow{OM}) \cdot \overrightarrow{e_b} + (\overrightarrow{ZO} + \overrightarrow{OM}) \cdot \overrightarrow{e_c} = 0$$
8. $$\overrightarrow{OM} \cdot (\overrightarrow{e_a} + \overrightarrow{e_b} + \overrightarrow{e_c}) = 0$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/figures/art07-fig04.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/584">
</figure>

Có hai trường hợp xảy ra:
- **TH1:** Tam giác $$ABC$$ đều. Dễ thấy $$\overrightarrow{e_a} + \overrightarrow{e_b} + \overrightarrow{e_c} = \overrightarrow{0}$$, nên hệ thức đúng với mọi $$M$$ nằm trong tam giác $$ABC$$. Quỹ tích là miền trong tam giác $$ABC$$.
- **TH2:** Tam giác $$ABC$$ không đều. Khi đó $$\overrightarrow{e_a} + \overrightarrow{e_b} + \overrightarrow{e_c} \ne \overrightarrow{0}$$. Theo bổ đề trên, quỹ tích là giao của miền trong tam giác $$ABC$$ và một đường thẳng. Gọi $$O, I$$ theo thứ tự là tâm đường tròn ngoại tiếp và nội tiếp; $$P, Q$$ là giao của $$OI$$ và biên của tam giác $$ABC$$. Đương nhiên $$O, I$$ thỏa mãn điều kiện đề bài, suy ra quỹ tích những điểm $$M$$ là đoạn $$PQ$$.

*Nhận xét (Nguyễn Minh Hà):* Có 5 bạn gửi lời giải từ Hưng Yên, Thanh Hóa, Hà Tĩnh, Đà Nẵng và Lâm Đồng.

## Bài L1/584

*Một xi-lanh cách nhiệt được đặt thẳng đứng, chứa một lượng khí lí tưởng. Xi-lanh được đậy kín bằng một pít-tông mỏng, dẫn nhiệt tốt, có khối lượng $$M$$ và diện tích $$S$$. Ban đầu, hệ đang ở trạng thái cân bằng, pít-tông cách đáy xi-lanh một đoạn $$h_0$$ và nhiệt độ của khí là $$T_0$$. Áp suất khí quyển bên ngoài là $$p_0$$. Giả sử pít-tông bị kẹt không thể di chuyển. Nếu nhiệt độ khối khí tăng lên một lượng $$\Delta t$$ thì áp suất của khối khí sẽ tăng thêm một lượng $$\Delta p$$. Biểu thức $$\Delta p$$ phụ thuộc nhiệt độ ban đầu $$T_0$$ như thế nào?*

**Lời giải.** Ban đầu pít-tông cân bằng, áp suất khí trong xi-lanh: $$p_1 = p_0 + \dfrac{Mg}{S}$$; thể tích khí $$V_1 = Sh_0$$; nhiệt độ $$T_0$$.

Trạng thái khí sau khi tăng nhiệt độ: $$V = \text{hằng số} = Sh_0$$; $$T_2 = T_0 + \Delta t$$.

Ta có:

$$\frac{p_1}{T_1} = \frac{p_2}{T_2} \Rightarrow p_2 = \frac{p_1 T_2}{T_1} = \left(p_0 + \frac{Mg}{S}\right) \cdot \frac{T_0 + \Delta t}{T_0} = \left(p_0 + \frac{Mg}{S}\right)\left(1 + \frac{\Delta t}{T_0}\right).$$

Độ tăng áp suất:

$$\Delta p = p_2 - p_1 = \left(p_0 + \frac{Mg}{S}\right) \cdot \frac{\Delta t}{T_0}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Tuyên dương các bạn có lời giải đúng từ Đồng Tháp, Hà Tĩnh, TP. Hồ Chí Minh và Lâm Đồng.

## Bài L2/584

*Một khung dây hình chữ nhật có điện trở $$0{,}02\;\Omega$$, chiều dài $$2\text{ dm}$$, chiều rộng $$1{,}14\text{ dm}$$. Khung dây đặt trong từ trường đều có vectơ $$\overrightarrow{B}$$ vuông góc với mặt phẳng khung, với $$B = 0{,}1\text{ T}$$. Người ta uốn nhanh khung dây nói trên thành một vòng dây hình tròn ngay trong từ trường đều nói trên. Điện lượng di chuyển trong khung bằng bao nhiêu $$\text{mC}$$? (Kết quả làm tròn đến phần nguyên).*

**Lời giải.** Ta có suất điện động cảm ứng $$\lvert e_c \rvert = \left\lvert\dfrac{\Delta\Phi}{\Delta t}\right\rvert = B\left\lvert\dfrac{\Delta S}{\Delta t}\right\rvert \quad (1)$$.

Lại có chu vi của khung dây hình chữ nhật và vòng dây hình tròn bằng nhau:

$$C_{\text{tròn}} = C_{\text{chữ nhật}} \Leftrightarrow 2\pi r = 2(2 + 1{,}14) \Rightarrow r = \frac{3{,}14}{\pi} \text{ (dm)}.$$

Độ biến thiên diện tích:

$$\Delta S = S_{\text{tròn}} - S_{\text{chữ nhật}} = \pi\left(\frac{3{,}14}{\pi} \cdot 0{,}1\right)^2 - 2 \cdot 1{,}14 \cdot 0{,}1^2.$$

Dòng điện cảm ứng xuất hiện trong khung $$i_c = \dfrac{e_c}{R} = \dfrac{\Delta q}{\Delta t} \Rightarrow \Delta q = i_c \Delta t = \dfrac{e_c}{R} \Delta t \quad (2)$$.

Thay (1) vào (2) ta được:

$$\Delta q = B \cdot \frac{\Delta S}{R} = \frac{0{,}1\left[\pi\left(\dfrac{3{,}14}{\pi} \cdot 0{,}1\right)^2 - 2 \cdot 1{,}14 \cdot 0{,}1^2\right]}{0{,}02} \approx 0{,}043\text{ C} = 43\text{ mC}.$$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương các bạn có lời giải đúng từ Hưng Yên, Đồng Tháp, Hà Tĩnh, TP. Hồ Chí Minh và Lâm Đồng.
