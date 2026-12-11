---
layout: thtt_article
title: "Một hướng tổng quát của bất đẳng thức Nesbit"
slug: "01-mot-huong-tong-quat-cua-bat-dang-thuc-nesbit"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: 289
month: "07"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/289/01-mot-huong-tong-quat-cua-bat-dang-thuc-nesbit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/photos/header-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

Chắc các bạn đã biết bất đẳng thức sau do nhà toán học Anh Nesbit (Nashbitt) đưa ra năm 1905: *"Với các số dương $a, b, c$ thì*

$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{3}{2}\text{."}$$

Trong cuốn sách *"500 bài toán chọn lọc về bất đẳng thức"* của PGS. Phan Huy Khải, tôi gặp bài toán tổng quát:

**Bài toán 1.** Cho các số dương $a, b, c$ và số nguyên dương $n$, chứng minh rằng

$$\frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} \ge \frac{3}{2}\left(\frac{a+b+c}{3}\right)^{n-1} \qquad (*)$$

*(Ta coi $x^0 = 1$ với $x \ne 0$.)*

Tác giả đã sử dụng bất đẳng thức Bunhiacôpxki mở rộng để giải bài toán này.

Tôi thử tìm một lời giải khác, sử dụng kiến thức lớp 9 và thật tuyệt vời khi phát hiện ra kết quả tốt hơn:

**Bài toán 2.** Cho các số dương $a, b, c$ và số nguyên dương $n$, chứng minh rằng

$$\frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} \ge \frac{1}{2}\left(a^{n-1} + b^{n-1} + c^{n-1}\right) \qquad (**)$$

**Lời giải.**

a) Nếu $n = 1$ ta có bất đẳng thức Nesbit.

b) Nếu $n \ge 2$, vì $a, b > 0$ nên

$$(a^{n-2} - b^{n-2})(a - b) \ge 0$$

$$\Rightarrow a^{n-1} - a^{n-2}b - ab^{n-2} + b^{n-1} \ge 0$$

$$\Rightarrow a^{n-1} + b^{n-1} \ge a^{n-2}b + b^{n-2}a \qquad (1)$$

Tương tự có

$$b^{n-1} + c^{n-1} \ge b^{n-2}c + c^{n-2}b \qquad (2)$$

$$a^{n-1} + c^{n-1} \ge a^{n-2}c + c^{n-2}a \qquad (3)$$

Mặt khác theo bất đẳng thức Côsi cho hai số không âm, ta có

$$\frac{a^n}{b+c} + \frac{a^{n-2}(b+c)}{4} \ge 2\sqrt{\frac{a^n}{b+c} \cdot \frac{a^{n-2}(b+c)}{4}}$$

$$\Rightarrow \frac{a^n}{b+c} + \frac{a^{n-2}b + a^{n-2}c}{4} \ge a^{n-1} \qquad (4)$$

Tương tự, có

$$\frac{b^n}{c+a} + \frac{b^{n-2}c + b^{n-2}a}{4} \ge b^{n-1} \qquad (5)$$

$$\frac{c^n}{a+b} + \frac{c^{n-2}a + c^{n-2}b}{4} \ge c^{n-1} \qquad (6)$$

Từ $(1), (2), (3), (4), (5), (6)$ có

$$\frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} + \frac{a^{n-1} + b^{n-1}}{4} + \frac{b^{n-1} + c^{n-1}}{4} + \frac{c^{n-1} + a^{n-1}}{4} \ge a^{n-1} + b^{n-1} + c^{n-1}$$

suy ra

$$\frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} \ge \frac{1}{2}\left(a^{n-1} + b^{n-1} + c^{n-1}\right) \qquad (\text{đpcm}).$$

Bạn đọc hãy chứng minh bất đẳng thức sau bằng quy nạp và dựa vào $(1)$:

$$a^{n-1} + b^{n-1} + c^{n-1} \ge 3\left(\frac{a+b+c}{3}\right)^{n-1}.$$

Từ đó bất đẳng thức $(**)$ chặt hơn bất đẳng thức $(*)$.

Tôi thật sự sung sướng, nhưng ... lại phát hiện trong quyển sách *"10000 bài toán sơ cấp bất đẳng thức"* của PGS. Phan Huy Khải có một kết quả chặt hơn nữa như sau:

**Bài toán 3.** Cho các số dương $a, b, c$ và số nguyên dương $n$, chứng minh rằng:

$$\frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} \ge \frac{3}{2}\left(\frac{a^n + b^n + c^n}{a+b+c}\right) \qquad (***)$$

**Lời giải.** Vai trò $a, b, c$ như nhau, không mất tính tổng quát giả sử $a \le b \le c$.

Ta có $a+b \le a+c \le b+c$ và

$$\frac{c^n}{a+b} \ge \frac{b^n}{a+c} \ge \frac{a^n}{b+c}.$$

Áp dụng bất đẳng thức Trêbusép ta có

$$[(a+b) + (a+c) + (b+c)]\left(\frac{c^n}{a+b} + \frac{b^n}{a+c} + \frac{a^n}{b+c}\right) \ge 3(a^n + b^n + c^n)$$

$$\Rightarrow \frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} \ge \frac{3}{2}\left(\frac{a^n + b^n + c^n}{a+b+c}\right).$$

Mà theo $(1), (2), (3)$ khi thay $n$ bởi $n+1$ thì

$$3\left(\frac{a^n + b^n + c^n}{a+b+c}\right) \ge a^{n-1} + b^{n-1} + c^{n-1}$$

nên bất đẳng thức $(***)$ chặt hơn bất đẳng thức $(**)$.

Lời giải thật độc đáo, tuy nhiên bất đẳng thức Trêbusép không được học ở trường phổ thông nên để có lời giải trên phải giải bài toán phụ là chứng minh bất đẳng thức Trêbusép. Do vậy lời giải bài toán trở nên dài dòng và khó khăn.

Đặc biệt, từ lời giải bài toán 2, tôi đã tìm được lời giải khác của bài toán 3 như sau:

Cho $a, b, c > 0$ và $n$ nguyên dương. Thay $n$ bởi $n+1$ trong $(4)$ ta có:

$$\frac{a^{n+1}}{b+c} + \frac{a^{n-1}b + a^{n-1}c}{4} \ge a^n$$

$$\Rightarrow \frac{a^n(b+c)}{b+c} + \frac{a^{n+1}}{b+c} + \frac{a^{n-1}b + a^{n-1}c}{4} \ge a^n + a^n$$

$$\Rightarrow \frac{a^n(a+b+c)}{b+c} + \frac{a^{n-1}b + a^{n-1}c}{4} \ge 2a^n \qquad (7)$$

Tương tự

$$\frac{b^n(a+b+c)}{c+a} + \frac{b^{n-1}c + b^{n-1}a}{4} \ge 2b^n \qquad (8)$$

$$\frac{c^n(a+b+c)}{a+b} + \frac{c^{n-1}a + c^{n-1}b}{4} \ge 2c^n \qquad (9)$$

Từ $(7), (8), (9)$ với chú ý rằng theo $(1)$ có $a^n + b^n \ge a^{n-1}b + b^{n-1}a$, $b^n + c^n \ge b^{n-1}c + c^{n-1}b$, $c^n + a^n \ge c^{n-1}a + a^{n-1}c$, suy ra

$$(a+b+c)\left(\frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b}\right) \ge \frac{3}{2}\left(a^n + b^n + c^n\right)$$

$$\Rightarrow \frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} \ge \frac{3}{2}\left(\frac{a^n + b^n + c^n}{a+b+c}\right).$$

Như vậy, chúng ta đã tìm được một hướng tổng quát của bất đẳng thức Nesbit chỉ bằng kiến thức toán của THCS:

*Với các số dương $a, b, c$ và số nguyên dương $n$ thì*

$$\frac{a^n}{b+c} + \frac{b^n}{c+a} + \frac{c^n}{a+b} \ge \frac{3}{2}\left(\frac{a^n + b^n + c^n}{a+b+c}\right) \ge \frac{1}{2}\left(a^{n-1} + b^{n-1} + c^{n-1}\right) \ge \frac{3}{2}\left(\frac{a+b+c}{3}\right)^{n-1}.$$

---

### Lời Tòa soạn

- Bài viết trên cho chúng ta một hướng tổng quát bất đẳng thức Nesbit. Bài toán 2 đã được phát biểu trong cuốn *"Các bài giảng luyện thi môn Toán"*, tập I, NXB Giáo dục, 1993.
- Một hướng tổng quát khác đã được giới thiệu trên THTT năm 1979 là: *"Phải chăng với $a_1, a_2, \ldots, a_n > 0$ thì*

$$\frac{a_1}{a_2 + a_3} + \frac{a_2}{a_3 + a_4} + \dots + \frac{a_{n-1}}{a_n + a_1} + \frac{a_n}{a_1 + a_2} \ge \frac{n}{2}\text{ ?}"$$

Câu hỏi đó nêu ra từ năm 1908 và 50 năm sau, nhà toán học Anh Môđen (Mordel) mới chứng minh được đối với $n = 4, 5, 6$.

Trên THTT (1/1976) tác giả Lê Quốc Hán chứng minh với $n = 4$, các tác giả Ngô Cảnh Hưng, Trần Quang, Lê Thống Nhất đã chứng minh với $n = 4, 5, 6$ (THTT 1/1979). Các bạn có thể tìm thấy các lời giải này trong quyển *Bất đẳng thức* của PGS. Phan Đức Chính, NXB GD – 1993.

Đến nay người ta đã khẳng định được:
1) Kết quả đúng với $n \le 12$.
2) Kết quả không đúng với số chẵn $n \ge 14$ và số lẻ $n \ge 27$.

---

### Câu lạc bộ THTT — Cuộc chơi đầu thiên niên kí mới

Mời các bạn tham gia cuộc chơi hàng tháng **ĐOÁN TUỔI VÀ BIẾT AI QUA ẢNH**.

Bạn hãy cắt phiếu cuộc chơi và dán ở bên ngoài phong bì gửi Tòa soạn THTT sau khi đã điền câu trả lời. Bên trong phong bì bạn có thể viết cảm tưởng về cuộc chơi nhưng không gửi bài khác. Nhớ ghi địa chỉ của bạn!
