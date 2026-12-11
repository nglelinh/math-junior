---
layout: thtt_article
title: "Các công thức của số π và một bất đẳng thức đẹp"
slug: "09-cac-cong-thuc-cua-so-pi-va-mot-bat-dang-thuc-dep"
section: "Bạn có biết"
author: "Trần Đức Sơn (Đồng Nai)"
issue: 557
month: 11
year: 2023
magazine_pages: "39–40"
lang: vi
permalink: /thtt/557/09-cac-cong-thuc-cua-so-pi-va-mot-bat-dang-thuc-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết">
</figure>

Trong bài này ta sẽ nói về hai công thức khác nhau để tính số pi và từ đó rút ra được một bất đẳng thức đẹp và khó.

### 1. Giới thiệu

Số pi được định nghĩa bằng chu vi đường tròn chia cho đường kính của nó. Chúng ta hầu như ai cũng biết về số pi khi học về đường tròn ở bậc học cấp hai. Trong bài này tôi xin được nói về hai công thức để tính số pi. Công thức đầu tiên là dựa vào khai triển Maclaurin cho hàm số ($\operatorname{arctg} x$) ở bậc đại học. Một số bạn học chuyên toán cũng có thể biết đến, công thức như sau:
$$\operatorname{arctg} x = \sum_{n = 0}^{\infty} \frac{(-1)^n}{2n + 1} x^{2n + 1}.$$

Tại $x = 1$ ta có công thức tính pi là
$$\frac{\pi}{4} = \operatorname{arctg} 1 = 1 - \frac{1}{3} + \frac{1}{5} - \dots + \frac{(-1)^n}{2n + 1} + \dots = \sum_{n = 0}^{\infty} \frac{(-1)^n}{2n + 1} \quad (1).$$

Công thức thứ hai có lịch sử khá lâu đời. Vào năm 1655, *John Wallis* đã viết ra công thức trứ danh này. Đây là một công thức nổi tiếng nhưng chắc không nhiều người được biết đến nó. Nó có một chứng minh sơ cấp rất đẹp của *Wastlund* (xem [1]). Công thức như sau:
$$\frac{2}{1}\cdot\frac{2}{3}\cdot\frac{4}{3}\cdot\frac{4}{5}\dots\frac{2n}{2n - 1}\cdot\frac{2n}{2n + 1}\dots = \frac{\pi}{2} \quad (2).$$

Xét tích riêng
$$P_n = \frac{2}{1}\cdot\frac{2}{3}\cdot\frac{4}{3}\cdot\frac{4}{5}\dots\frac{2n}{2n - 1}\cdot\frac{2n}{2n + 1},$$
ta thấy rằng $\lim_{n \to \infty} P_n = \dfrac{\pi}{2}$. Nếu chúng ta nhóm lại các thừa số một cách khác thì nhận được:
$$\lim_{n \to \infty} P_n = \lim_{n \to \infty} \frac{2}{1}\cdot\frac{2n}{2n + 1}\cdot\left(\frac{2}{3}\cdot\frac{4}{3}\right)\left(\frac{4}{5}\cdot\frac{6}{5}\right)\dots\left(\frac{2n - 2}{2n - 1}\cdot\frac{2n}{2n - 1}\right) = 2\cdot\prod_{k = 1}^{\infty}\left(1 - \frac{1}{(2k + 1)^2}\right) = \frac{\pi}{2}.$$

Từ đây ta có công thức khá đẹp, một dạng khác của (2) như sau:
$$\prod_{n = 1}^{\infty}\left(1 - \frac{1}{(2n + 1)^2}\right) = \frac{\pi}{4} \quad (3).$$

Từ (1) và (3) ta nhận được một bất đẳng thức đẹp và khó qua định lý sau đây:

**Định lý 1.** *Với mọi số tự nhiên $n$ ta có bất đẳng thức*
$$\left(1 - \frac{1}{3^2}\right)\left(1 - \frac{1}{5^2}\right)\dots\left(1 - \frac{1}{(4n + 3)^2}\right) > 1 - \frac{1}{3} + \frac{1}{5} - \dots + \frac{1}{4n + 1} - \frac{1}{4n + 3}.$$

### 2. Bổ đề

Bất đẳng thức trong định lý 1 là dễ dàng khi $n = 0$, lúc đó nó là $\dfrac{8}{9} > \dfrac{2}{3}$. Tuy nhiên ta sẽ gặp khó khăn khi $n$ tăng dần. Vì khi đó vế trái thì giảm dần trong khi vế phải lại tăng dần. Để chứng minh định lý 1 ta cần bổ đề đơn giản dưới đây.

**Bổ đề 1.**
- i) *Cho dãy giảm $s_1 > s_2 > s_3 > \dots$ sao cho $\lim_{n \to \infty} s_n = a$. Vậy thì $s_n > a, \forall n$.*
- ii) *Cho dãy tăng $s_1 < s_2 < s_3 < \dots$ sao cho $\lim_{n \to \infty} s_n = a$. Vậy thì $s_n < a, \forall n$.*

*Chứng minh.*
i) Giả sử ngược lại tồn tại chỉ số $k$ sao cho $s_k < a$ *(hoặc $s_k \le a$, khi đó vì dãy giảm chặt nên $s_{k+1} < a$)*. Đặt $\varepsilon = a - s_k > 0$, vì dãy giảm nên ta cũng sẽ có $s_n < a, \forall n \ge k$. Hay $|s_n - a| > \varepsilon, \forall n > k$. Điều này là vô lý vì $\lim_{n \to \infty} s_n = a$. Mâu thuẫn này dẫn tới điều phải chứng minh.

ii) Tương tự như chứng minh trên.

### 3. Chứng minh định lý 1

Đặt tổng riêng của (1) là
$$a_n = 1 - \frac{1}{3} + \frac{1}{5} - \dots + \frac{(-1)^n}{2n + 1}.$$

Khi này ta xét $n$ chẵn ($n = 2m$) và $n$ lẻ ($n = 2m + 1$). Dễ thấy rằng
$$a_2 > a_4 > \dots > a_{2m} > \dots \quad \text{và} \quad a_1 < a_3 < \dots < a_{2m + 1} < \dots$$

Vì $\lim_{n \to \infty} a_n = \dfrac{\pi}{4}$ nên $\lim_{m \to \infty} a_{2m} = \lim_{m \to \infty} a_{2m + 1} = \dfrac{\pi}{4}$.

Bây giờ áp dụng bổ đề 1 ta nhận được các bất đẳng thức sau:
$$a_2 > a_4 > \dots > a_{2m} > \dots > \frac{\pi}{4} \quad (4);$$
$$a_1 < a_3 < \dots < a_{2m + 1} < \dots < \frac{\pi}{4} \quad (5).$$

Đặt tích riêng của (3) là:
$$b_n = \left(1 - \frac{1}{3^2}\right)\left(1 - \frac{1}{5^2}\right)\dots\left(1 - \frac{1}{(2n + 1)^2}\right).$$

Tương tự ta thấy $b_1 > b_2 > b_3 > \dots > b_{2m} > b_{2m + 1} > \dots$

Vì $\lim_{n \to \infty} b_n = \dfrac{\pi}{4}$ nên $\lim_{m \to \infty} b_{2m} = \lim_{m \to \infty} b_{2m + 1} = \dfrac{\pi}{4}$.

Lại áp dụng bổ đề 1 ta có $b_n > \dfrac{\pi}{4}$, nói riêng ta thu được:
$$b_1 > b_3 > \dots > b_{2m + 1} > \dots > \frac{\pi}{4} \quad (6).$$

Từ (5) và (6) ta có $b_{2m + 1} > \dfrac{\pi}{4} > a_{2n + 1}, \forall m, n$. Vậy ta có:
$$\left(1 - \frac{1}{3^2}\right)\left(1 - \frac{1}{5^2}\right)\dots\left(1 - \frac{1}{(4n + 3)^2}\right) > 1 - \frac{1}{3} + \frac{1}{5} - \dots + \frac{1}{4n + 1} - \frac{1}{4n + 3}.$$

Đây chính là định lý 1 (đpcm).

*Nhận xét.* Dựa theo chứng minh này chúng ta có thể phát biểu và chứng minh định lý 1 theo dạng tổng quát hơn, phát biểu đó là:

**Định lý 2.** *Với mọi số tự nhiên $m, n$ ta có bất đẳng thức*
$$\left(1 - \frac{1}{3^2}\right)\left(1 - \frac{1}{5^2}\right)\dots\left(1 - \frac{1}{(4m + 3)^2}\right) > 1 - \frac{1}{3} + \frac{1}{5} - \dots + \frac{1}{4n + 1} - \frac{1}{4n + 3}.$$

**Tài liệu tham khảo:**
[1] Wastlund, J. (2007). *An Elementary Proof of the Wallis Product Formula for pi*. Amer. Math. Monthly. **114** (10): 914–917.

---

## ĐỐ VUI: CHIA BÁNH

**Bài toán.** *Trong một buổi sinh nhật của bạn Văn có tất cả $36$ bạn (kể cả Văn) và một chiếc bánh gato hình chữ nhật có kích thước $64 \times 66$ (cm). Khi Văn chia bánh cho mọi người thì ai cũng muốn phần bánh của mình phải là hình vuông và chiếc bánh phải chia hết cho $36$ người. Văn lúng túng chưa biết chia như thế nào cho hợp lí. Bạn có thể giúp Văn chia chiếc bánh đó được không?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/09-chia-banh.svg' | relative_url }}" alt="Hình vẽ Đố vui Chia bánh hình chữ nhật 64 x 66 cm">
</figure>

*Nguyễn Văn Bản (GV THCS Thanh Yên, Điện Biên)*
