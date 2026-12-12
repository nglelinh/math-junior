---
layout: thtt_article
title: "Một vài dạng toán tổ hợp thường gặp trong các kỳ thi học sinh giỏi THCS và tuyển sinh vào lớp 10"
slug: "mot-vai-dang-toan-to-hop-thuong-gap"
section: "Dành cho Trung học Cơ sở"
author: "Đoàn Khánh Tuyên (GV THCS Nguyễn Khuyến, Chư Sê, Gia Lai) – Trần Minh Vũ (GV THPT chuyên Hùng Vương, Gia Lai) – Võ Tá Quang Nhật (SV K67 ĐH Bách Khoa Hà Nội)"
issue: 577
month: 7
year: 2025
magazine_pages: "1–9"
pages: "1–9"
lang: vi
permalink: /thtt/577/mot-vai-dang-toan-to-hop-thuong-gap/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong các kỳ thi học sinh giỏi lớp 9 và tuyển sinh vào lớp 10, các bài toán tổ hợp và suy luận logic thường nằm ở câu cuối cùng của đề thi với độ khó tương đương bài bất đẳng thức. Bài viết phân loại một số dạng toán tổ hợp tiêu biểu cùng lời giải ngắn gọn, giúp học sinh nắm bắt phương pháp tiếp cận hiệu quả.

## I. Những dạng toán thường gặp

### 1. Những bài toán về quen biết

Những bài toán dạng này thường sử dụng nguyên lý bù trừ, biểu đồ Ven hoặc ý tưởng đếm bằng hai cách.

**Thí dụ 1.1** *(Thi HSG lớp 9, TP Hà Nội, năm học 2011–2012).* Trong một hội nghị có $$100$$ đại biểu, mỗi người quen biết với ít nhất $$67$$ người khác. Chứng minh rằng có ít nhất $$4$$ người mà mỗi người đều quen biết với $$3$$ người còn lại.

**Lời giải.** Chọn một người bất kỳ là $$A$$ và một người quen của $$A$$ là $$B$$. Gọi $$X_A, X_B$$ lần lượt là tập các người quen của $$A$$ và $$B$$, còn $$X_{A \cap B}$$ là tập các người quen chung của $$A$$ và $$B$$. Vì $$n(X_A \cup X_B) \le 100$$ nên

$$100 \ge n(X_A \cup X_B) = n(X_A) + n(X_B) - n(X_{A \cap B}) \ge 67 + 67 - n(X_{A \cap B}).$$

Suy ra $$n(X_{A \cap B}) \ge 34$$. Gọi $$Y$$ là tập gồm $$34$$ người bất kỳ thuộc $$X_{A \cap B}$$; ta chỉ cần chứng minh trong $$Y$$ có ít nhất $$2$$ người quen nhau. Giả sử ngược lại, $$34$$ người trong $$Y$$ đôi một không quen nhau. Xét một người $$C \in Y$$: ngoài $$A$$ và $$B$$, người $$C$$ quen ít nhất $$65$$ người khác và không ai trong số này thuộc $$33$$ người còn lại của $$Y$$. Khi đó số người trong hội nghị ít nhất là

$$2 + 1 + 33 + 65 = 101 > 100,$$

mâu thuẫn. Vậy trong $$Y$$ có ít nhất hai người quen nhau, tạo với $$A, B$$ nhóm $$4$$ người đôi một quen nhau.

**Thí dụ 1.2** *(Thi HSG lớp 9, Sở GD&ĐT Gia Lai, năm học 2020–2021).* Trong một cuộc họp có $$6$$ đại biểu, cứ $$3$$ đại biểu bất kỳ thì có $$2$$ người quen nhau. Chứng minh rằng luôn có $$3$$ đại biểu mà mỗi người đều quen với $$2$$ người còn lại.

**Lời giải.** Từ giả thiết rút ra hai nhận xét:
- *Nhận xét 1:* Hai người bất kỳ cùng không quen một người thứ ba thì phải quen nhau.
- *Nhận xét 2:* Ba người bất kỳ cùng không quen một người thứ tư thì đôi một quen nhau (thỏa mãn yêu cầu).

Chọn một nhóm $$3$$ người; theo giả thiết có $$2$$ người quen nhau là $$A$$ và $$B$$. Xét $$4$$ người còn lại:
- *Trường hợp 1:* Có một người quen cả $$A$$ và $$B$$ thì ta có ngay bộ ba cần tìm.
- *Trường hợp 2:* Có ít nhất $$3$$ người không quen $$A$$ (hoặc không quen $$B$$), theo Nhận xét 2 ta có điều phải chứng minh.
- *Trường hợp 3:* Trong $$4$$ người còn lại có $$C, D$$ cùng quen $$A$$ nhưng không quen $$B$$. Theo Nhận xét 1, $$C$$ và $$D$$ quen nhau, nên bộ ba $$A, C, D$$ đôi một quen nhau.

**Thí dụ 1.3** *(Thi HSG lớp 9, Sở GD&ĐT Nghệ An, năm học 2020–2021).* Trong một hoạt động ngoại khóa có $$20$$ giáo viên và $$80$$ học sinh. Biết mỗi giáo viên quen ít nhất $$65$$ người và mỗi học sinh quen tối đa $$12$$ người (quan hệ quen biết có tính hai chiều). Ban tổ chức xếp họ thành $$41$$ nhóm. Hỏi có thể xếp sao cho mọi nhóm đều có hai người quen nhau hay không?

**Lời giải.** Giả sử xếp được thành $$41$$ nhóm như vậy. Vì chỉ có $$20$$ giáo viên nên có ít nhất $$21$$ nhóm chỉ gồm toàn học sinh, suy ra có ít nhất $$21$$ cặp học sinh quen nhau (mỗi cặp đóng góp $$2$$ lượt quen học sinh). Khi đó tổng số lượt quen giáo viên của $$80$$ học sinh không vượt quá

$$80 \cdot 12 - 2 \cdot 21 = 918.$$

Mặt khác, mỗi giáo viên quen ít nhất $$65$$ người, trong đó có tối đa $$19$$ giáo viên khác, nên mỗi giáo viên quen ít nhất $$65 - 19 = 46$$ học sinh. Suy ra tổng số lượt quen học sinh của $$20$$ giáo viên ít nhất là $$20 \cdot 46 = 920 > 918$$, mâu thuẫn với tính hai chiều của quan hệ quen biết. Vậy không thể xếp được.

**Thí dụ 1.4** *(Thi HSG lớp 9, Sở GD&ĐT Bình Dương, năm học 2024–2025).* Tại một buổi giao lưu có $$100$$ người gồm $$15$$ giáo viên và $$85$$ học sinh. Mỗi giáo viên quen ít nhất $$70$$ người khác; mỗi học sinh quen không quá $$10$$ người khác. Họ được phân vào $$21$$ phòng. Chứng minh rằng có một phòng không chứa cặp nào quen nhau.

*(Nhận xét: Các bài toán dạng này giúp học sinh làm quen với Lý thuyết đồ thị, trong đó mỗi người là một đỉnh, mỗi cặp quen nhau là một cạnh, và số người quen là bậc của đỉnh).*

### 2. Những bài toán có dấu hiệu tổng liên tiếp

Phương pháp phổ biến là xây dựng dãy các tổng tiền tố $$S_k$$ rồi áp dụng nguyên lý Dirichlet.

**Thí dụ 2.1** *(Đề toán chuyên Tin, Gia Lai, năm học 2022–2023).* Viết $$11$$ số tự nhiên khác nhau tùy ý thành hàng ngang. Chứng minh rằng có một số chia hết cho $$11$$ hoặc một vài số liên tiếp có tổng chia hết cho $$11$$.

**Lời giải.** Gọi $$11$$ số đó là $$a_1, a_2, \dots, a_{11}$$ và xét $$11$$ tổng liên tiếp

$$S_1 = a_1, \quad S_2 = a_1 + a_2, \quad \dots, \quad S_{11} = a_1 + a_2 + \dots + a_{11}.$$

Nếu có một tổng $$S_k$$ chia hết cho $$11$$ thì bài toán được chứng minh. Nếu không có tổng nào chia hết cho $$11$$, vì khi chia cho $$11$$ chỉ có $$10$$ số dư khác $$0$$ nên theo nguyên lý Dirichlet tồn tại $$m > n$$ sao cho $$S_m$$ và $$S_n$$ cùng số dư khi chia cho $$11$$. Khi đó $$S_m - S_n = a_{n+1} + \dots + a_m$$ chia hết cho $$11$$.

**Thí dụ 2.2** *(Thi HSG lớp 9, Sở GD&ĐT Gia Lai, năm học 2011–2012).* Lớp 9A có $$7$$ học sinh ném được tất cả $$100$$ quả bóng vào rổ, số bóng mỗi em ném được đôi một khác nhau. Chứng minh rằng có $$3$$ học sinh ném được tổng số bóng không ít hơn $$30$$ quả.

**Lời giải.** Sắp xếp số bóng của $$7$$ em tăng dần là $$a_1 < a_2 < \dots < a_7$$ và đặt

$$S_1 = a_1+a_2+a_3,\; S_2 = a_2+a_3+a_4,\; S_3 = a_3+a_4+a_5,\; S_4 = a_4+a_5+a_6,\; S_5 = a_5+a_6+a_7.$$

Vì $$a_1 + \dots + a_7 = 100$$ và $$a_1$$ nhỏ nhất nên $$7a_1 < 100 \Rightarrow a_1 < 14$$. Giả sử mọi tổng $$S_i < 30$$. Khi đó

$$a_1 + a_2 + a_3 + a_4 = 100 - (a_5 + a_6 + a_7) > 70 \Rightarrow a_1 > 70 - (a_2 + a_3 + a_4) > 40,$$

mâu thuẫn với $$a_1 < 14$$. Vậy tồn tại ít nhất một bộ ba có tổng không bé hơn $$30$$.

**Thí dụ 2.3** *(Thi HSG lớp 9, Sở GD&ĐT Bà Rịa – Vũng Tàu, năm học 2021–2022).* Trên bảng viết $$101$$ số nguyên dương có tổng bằng $$300$$. Chứng minh rằng có thể chọn một số hoặc một vài số có tổng bằng $$100$$.

**Lời giải.** Gọi các số là $$a_1, a_2, \dots, a_{101}$$ và đặt $$S_k = a_1 + \dots + a_k$$ ($$k = 1, \dots, 101$$). Xét số dư của $$101$$ tổng này khi chia cho $$100$$:
- Nếu có một tổng bằng $$100$$ thì xong.
- Nếu có hai tổng $$S_m > S_n$$ cùng số dư khi chia cho $$100$$, vì $$0 < S_m - S_n < 300$$ nên $$S_m - S_n \in \{100, 200\}$$.
  - Nếu $$S_m - S_n = 100$$ thì $$a_{n+1} + \dots + a_m = 100$$.
  - Nếu $$S_m - S_n = 200$$ thì phần còn lại ngoài đoạn $$(a_{n+1}, \dots, a_m)$$ có tổng $$S_{101} - (S_m - S_n) = 300 - 200 = 100$$.

**Thí dụ 2.4.** Đặt các số $$1, 2, \dots, 25$$ trên một vòng tròn theo thứ tự tùy ý. Chứng minh rằng luôn có ba số liên tiếp có tổng lớn hơn hoặc bằng $$39$$.

**Lời giải.** Ký hiệu các số theo chiều vòng tròn là $$a_1, a_2, \dots, a_{25}$$ và xét $$25$$ tổng ba số liên tiếp $$S_1 = a_1 + a_2 + a_3$$, $$\dots$$, $$S_{25} = a_{25} + a_1 + a_2$$. Giả sử mọi $$S_i < 39$$ thì

$$S_1 + S_2 + \dots + S_{25} < 25 \cdot 39 = 975.$$

Trong khi đó, mỗi số xuất hiện đúng $$3$$ lần nên

$$S_1 + S_2 + \dots + S_{25} = 3(1 + 2 + \dots + 25) = 975,$$

mâu thuẫn. Vậy phải có ba số liên tiếp có tổng $$\ge 39$$.

**Thí dụ 2.5.** Một bà mẹ mỗi ngày cho con ít nhất $$1$$ cái kẹo nhưng mỗi tuần không quá $$12$$ cái kẹo. Chứng minh rằng trong một số ngày liên tiếp nào đó người mẹ cho con đúng $$20$$ cái kẹo.

**Lời giải.** Xét trong $$3$$ tuần ($$21$$ ngày), gọi số kẹo mỗi ngày là $$a_1, a_2, \dots, a_{21}$$ và đặt các tổng liên tiếp $$S_k = a_1 + \dots + a_k$$ ($$1 \le k \le 21$$). Ta có $$1 \le S_1 < S_2 < \dots < S_{21} \le 3 \cdot 12 = 36$$. Theo nguyên lý Dirichlet, trong $$21$$ số này có ít nhất hai số $$S_m > S_n$$ cùng số dư khi chia cho $$20$$. Vì $$0 < S_m - S_n < 36$$ và $$S_m - S_n$$ là bội của $$20$$, nên $$S_m - S_n = 20$$.

### 3. Những bài toán sử dụng dấu hiệu bất biến, đơn biến

Ta tìm một đại lượng không đổi (bất biến) hoặc biến đổi đơn điệu (đơn biến) qua mỗi thao tác.

**Thí dụ 3.1** *(Thi HSG lớp 9, Quảng Ninh, năm học 2021–2022).* Trên bảng có $$2022$$ số dương liên tiếp $$1, 2, \dots, 2022$$. Mỗi lượt xóa hai số rồi viết thêm tổng của chúng cho đến khi còn một số. Hỏi số cuối cùng là chẵn hay lẻ?

**Lời giải.** Sau mỗi thao tác, tổng tất cả các số trên bảng không đổi. Ban đầu có $$1011$$ số chẵn và $$1011$$ số lẻ nên tổng ban đầu là số lẻ. Vậy số cuối cùng còn lại trên bảng là số lẻ.

**Thí dụ 3.2** *(Thi HSG lớp 9, Sở GD&ĐT Thái Nguyên, năm học 2024–2025).* Cho $$6$$ hộp $$H_1, \dots, H_6$$ chứa tương ứng $$n_1, \dots, n_6$$ viên bi sao cho $$n_1^3 + n_2^3 + n_3^3 + n_4^3 + n_5^3 + n_6^3 = 2027$$. Mỗi lần chọn ngẫu nhiên $$3$$ hộp và bỏ vào mỗi hộp $$1$$ viên bi. Hỏi có thể làm cho số bi ở $$6$$ hộp bằng nhau không?

**Lời giải.** Vì $$n^3 - n = n(n-1)(n+1) \vdots 3$$ với mọi $$n \in \mathbb{Z}$$, nên tổng số bi ban đầu $$S = \sum_{i=1}^6 n_i$$ đồng dư với $$\sum_{i=1}^6 n_i^3 = 2027 \equiv 2 \pmod{3}$$. Mỗi thao tác tăng tổng số bi thêm $$3$$, nên $$S \equiv 2 \pmod{3}$$ là bất biến. Nếu $$6$$ hộp có số bi bằng nhau thì $$S \vdots 6 \Rightarrow S \vdots 3$$, mâu thuẫn. Vậy không thể.

**Thí dụ 3.3** *(Thi HSG lớp 9, Sở GD&ĐT Bà Rịa – Vũng Tàu, 2024–2025).* Cho $$X = \{1, 2, \dots, 2025\}$$. Tìm số tự nhiên $$k$$ nhỏ nhất sao cho mọi tập con gồm $$k$$ phần tử của $$X$$ đều chứa hai số $$a > b$$ mà $$a + b$$ chia hết cho $$a - b$$.

**Lời giải.** Chia $$X$$ thành $$3$$ tập con theo số dư chia $$3$$: $$S_1$$ ($$675$$ số chia $$3$$ dư $$1$$), $$S_2$$ ($$675$$ số chia $$3$$ dư $$2$$), $$S_3$$ ($$675$$ số chia hết cho $$3$$). Hai số bất kỳ thuộc $$S_1$$ có hiệu chia hết cho $$3$$ nhưng tổng không chia hết cho $$3$$, nên không có cặp nào thỏa mãn; do đó $$k \ge 676$$.

Ta chứng minh $$k = 676$$ thỏa mãn. Xét $$676$$ số bất kỳ thuộc $$X$$ xếp tăng dần: $$1 \le a_1 < a_2 < \dots < a_{676} \le 2025$$. Khi đó $$a_{676} - a_1 \le 2024$$. Nếu tồn tại hiệu liên tiếp $$a_{i+1} - a_i \in \{1, 2\}$$ thì hai số đó thỏa mãn (nếu hiệu bằng $$1$$ thì hiển nhiên; nếu hiệu bằng $$2$$ thì hai số cùng tính chẵn lẻ nên tổng chia hết cho $$2$$). Ngược lại, nếu mọi $$a_{i+1} - a_i \ge 3$$ thì

$$a_{676} - a_1 = \sum_{i=1}^{675} (a_{i+1} - a_i) \ge 675 \cdot 3 = 2025 > 2024,$$

mâu thuẫn. Vậy $$k_{\min} = 676$$.

**Thí dụ 3.4** *(Thi HSG lớp 9, Sở GD&ĐT Nam Định, năm học 2021–2022).* Trên bàn có $$2021$$ đồng xu hai mặt xanh–đỏ đều đang ngửa mặt xanh. Mỗi lượt đổi mặt $$10$$ đồng xu bất kỳ. Hỏi sau $$2022$$ lượt có thể làm cả $$2021$$ đồng xu đều ngửa mặt đỏ không?

**Lời giải.** Gán mặt xanh là $$0$$, mặt đỏ là $$1$$. Ban đầu tổng các số là $$0$$ (chẵn). Nếu ở một lượt ta úp $$k$$ mặt đỏ thành xanh và ngửa $$10 - k$$ mặt xanh thành đỏ thì tổng thay đổi một lượng $$(10 - k) - k = 10 - 2k$$ (số chẵn), nên tổng luôn chẵn. Do đó không bao giờ đạt được tổng bằng $$2021$$ (số lẻ).

**Thí dụ 3.5** *(Thi HSG lớp 9, phòng GD&ĐT Thanh Trì, Hà Nội, năm học 2021–2022).* Trên bảng có ba số $$\sqrt{2},\; 2,\; \dfrac{1}{\sqrt{2}}$$. Mỗi lượt xóa hai số $$a, b$$ và thay bằng $$\dfrac{a+b}{\sqrt{2}}$$ và $$\dfrac{\lvert a-b \rvert}{\sqrt{2}}$$, giữ nguyên số thứ ba. Hỏi có thể thu được ba số $$\sqrt{2},\; 1+\sqrt{2},\; \dfrac{1}{2\sqrt{2}}$$ không?

**Lời giải.** Khi thay $$a, b$$ bởi $$x = \dfrac{a+b}{\sqrt{2}}$$ và $$y = \dfrac{\lvert a-b \rvert}{\sqrt{2}}$$ thì

$$x^2 + y^2 = \left(\frac{a+b}{\sqrt{2}}\right)^2 + \left(\frac{\lvert a-b \rvert}{\sqrt{2}}\right)^2 = \frac{a^2 + 2ab + b^2 + a^2 - 2ab + b^2}{2} = a^2 + b^2.$$

Do đó tổng bình phương ba số trên bảng là bất biến và bằng $$2 + 4 + \dfrac{1}{2} = \dfrac{13}{2}$$. Trong khi tổng bình phương của bộ ba mới là

$$\frac{1}{8} + 2 + (1 + \sqrt{2})^2 = \frac{1}{8} + 5 + 2\sqrt{2} \neq \frac{13}{2}.$$

Vậy không thể thu được bộ ba đó.

**Thí dụ 3.6** *(Thi HSG lớp 9, phòng GD&ĐT Nam Trực, Nam Định, năm học 2021–2022).* Trên bảng có ba số $$3, 4, 5$$. Mỗi lượt xóa hai số $$a, b$$ và thay bằng $$\dfrac{3a+4b}{5}$$ và $$\dfrac{4a-3b}{5}$$. Hỏi sau bao nhiêu lượt có thể thu được ba số $$7, 1, -1$$?

**Lời giải.** Ta có hằng đẳng thức bất biến

$$\left(\frac{3a+4b}{5}\right)^2 + \left(\frac{4a-3b}{5}\right)^2 = a^2 + b^2.$$

Do đó tổng bình phương ba số trên bảng luôn bằng $$3^2 + 4^2 + 5^2 = 50$$, trong khi $$7^2 + 1^2 + (-1)^2 = 51 \neq 50$$. Vậy không bao giờ thu được bộ ba $$7, 1, -1$$.

**Thí dụ 3.7** *(Thi thử vào THPT chuyên ĐHSP lần 3, năm 2021–2022).* Loan ghi lên bảng một số thực dương $$N$$. Sau đó thực hiện $$99$$ lần thao tác: xóa một số $$a$$ bất kỳ trên bảng rồi ghi thêm hai số thực dương $$b, c$$ thỏa mãn $$bc \le 4a^2$$. Chứng minh rằng trong $$100$$ số cuối cùng có ít nhất một số không lớn hơn $$100N$$.

**Lời giải.** Theo bất đẳng thức AM–GM, khi xóa $$a$$ và thay bằng $$b, c$$ với $$bc \le 4a^2$$ thì

$$\frac{1}{b} + \frac{1}{c} \ge \frac{2}{\sqrt{bc}} \ge \frac{1}{a}.$$

Như vậy tổng nghịch đảo các số trên bảng không giảm, tức luôn $$\ge \dfrac{1}{N}$$. Nếu cả $$100$$ số cuối cùng đều lớn hơn $$100N$$ thì tổng nghịch đảo của chúng nhỏ hơn $$100 \cdot \dfrac{1}{100N} = \dfrac{1}{N}$$, mâu thuẫn.

### 4. Những bài toán sử dụng nguyên lý cực hạn

**Định lý (Nguyên lý cực hạn).** *Mọi tập con khác rỗng của $$\mathbb{N}$$ đều có phần tử nhỏ nhất. Mọi tập con hữu hạn khác rỗng của $$\mathbb{N}$$ đều có phần tử lớn nhất.*

**Thí dụ 4.1** *(Olympic THPT chuyên Hạ Long, Quảng Ninh, năm học 2024–2025).* Cho $$20$$ điểm phân biệt gồm $$10$$ điểm xanh và $$10$$ điểm đỏ trên mặt phẳng, không có $$3$$ điểm nào thẳng hàng. Chứng minh rằng có thể nối mỗi điểm xanh với một điểm đỏ bằng $$10$$ đoạn thẳng đôi một không có điểm chung.

**Lời giải.** Số cách ghép cặp $$10$$ điểm xanh với $$10$$ điểm đỏ là hữu hạn ($$10!$$), nên tồn tại phương án $$T$$ có tổng độ dài $$10$$ đoạn thẳng nhỏ nhất. Ta chứng minh $$10$$ đoạn trong $$T$$ đôi một không cắt nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art01-fig01.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4.1: hai đoạn thẳng cắt nhau tại A">
</figure>

Giả sử có hai đoạn $$X_1\text{Đ}_1$$ và $$X_2\text{Đ}_2$$ cắt nhau tại $$A$$. Xét phương án $$T'$$ giữ nguyên $$8$$ đoạn còn lại và thay hai đoạn trên bằng $$X_1\text{Đ}_2$$ và $$X_2\text{Đ}_1$$. Theo bất đẳng thức tam giác:

$$X_1\text{Đ}_1 + X_2\text{Đ}_2 = (X_1A + A\text{Đ}_2) + (X_2A + A\text{Đ}_1) > X_1\text{Đ}_2 + X_2\text{Đ}_1,$$

mâu thuẫn với tính nhỏ nhất của $$T$$. Vậy $$T$$ là phương án thỏa mãn.

**Thí dụ 4.2** *(Thi HSG lớp 9, Chi Lăng, Lạng Sơn, năm học 2021–2022).* Trên mặt phẳng có $$99$$ điểm phân biệt sao cho trong $$3$$ điểm bất kỳ luôn có hai điểm có khoảng cách nhỏ hơn $$1$$. Chứng minh rằng tồn tại một hình tròn bán kính $$1$$ chứa không ít hơn $$50$$ điểm.

**Lời giải.** Vẽ $$99$$ hình tròn bán kính $$1$$ có tâm tại $$99$$ điểm đã cho; theo nguyên lý cực hạn tồn tại hình tròn $$(A, 1)$$ chứa nhiều điểm nhất. Giả sử $$(A, 1)$$ chứa không quá $$49$$ điểm. Khi đó có ít nhất $$50$$ điểm nằm ngoài $$(A, 1)$$; chọn một điểm $$B$$ trong số đó thì $$AB > 1$$. Hình tròn $$(B, 1)$$ cũng chứa không quá $$49$$ điểm, nên hai hình tròn $$(A, 1)$$ và $$(B, 1)$$ chứa tối đa $$49 + 49 = 98$$ điểm. Suy ra tồn tại điểm $$C$$ nằm ngoài cả hai hình tròn, tức $$CA > 1$$ và $$CB > 1$$. Bộ ba $$(A, B, C)$$ có các khoảng cách đôi một lớn hơn $$1$$, mâu thuẫn.

**Thí dụ 4.3** *(Thi HSG lớp 9, Quảng Trị, năm học 2021–2022).* Một phòng chờ hình vuông diện tích $$16\text{ m}^2$$ yêu cầu khoảng cách tối thiểu giữa hai người bất kỳ là $$2\text{ m}$$. Hỏi tại một thời điểm phòng chờ chứa được tối đa bao nhiêu người?

**Lời giải.** Phòng chờ là hình vuông cạnh $$4\text{ m}$$. Giả sử có $$k$$ người và khoảng cách nhỏ nhất giữa hai người là $$d \ge 2\text{ m}$$. Chia hình vuông cạnh $$4\text{ m}$$ thành $$9$$ hình vuông nhỏ bằng nhau, mỗi hình vuông nhỏ có cạnh $$\dfrac{4}{3}\text{ m}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art01-fig02.svg' | relative_url }}" alt="Chia hình vuông thành 9 hình vuông nhỏ">
</figure>

Hai điểm bất kỳ trong cùng một hình vuông nhỏ có khoảng cách không vượt quá $$\dfrac{4\sqrt{2}}{3} < 2 \le d$$, nên mỗi hình vuông nhỏ chứa tối đa $$1$$ người, suy ra $$k \le 9$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art01-fig03.svg' | relative_url }}" alt="Cách xếp 9 người tại 9 nút của lưới 2x2">
</figure>

Ta chỉ ra cách xếp $$9$$ người: chia phòng thành $$4$$ hình vuông cạnh $$2\text{ m}$$ và đặt $$9$$ người tại $$9$$ giao điểm (nút) như hình vẽ; khoảng cách hai người bất kỳ đều $$\ge 2\text{ m}$$. Vậy phòng chờ chứa tối đa $$9$$ người.

**Thí dụ 4.4** *(Thi HSG lớp 9, phòng GD&ĐT Đông Anh, Hà Nội, năm học 2021–2022).* Trên mặt phẳng có $$2022$$ điểm phân biệt. Chứng minh rằng tồn tại một hình tròn chứa $$1011$$ điểm đã cho và $$1011$$ điểm còn lại nằm ngoài hình tròn đó.

**Lời giải.** Số đường trung trực của các đoạn thẳng nối hai điểm bất kỳ là hữu hạn, nên tồn tại điểm $$M$$ không nằm trên bất kỳ đường trung trực nào. Khi đó các khoảng cách từ $$M$$ đến $$2022$$ điểm đôi một khác nhau; đánh số các điểm sao cho

$$MA_1 < MA_2 < \dots < MA_{1011} < MA_{1012} < \dots < MA_{2022}.$$

Chọn đường tròn tâm $$M$$ bán kính $$r = \dfrac{MA_{1011} + MA_{1012}}{2}$$. Khi đó $$A_1, \dots, A_{1011}$$ nằm trong $$(M, r)$$ và $$A_{1012}, \dots, A_{2022}$$ nằm ngoài $$(M, r)$$.

**Thí dụ 4.5** *(Thi HSG lớp 9, TP Ninh Bình, năm học 2021–2022).* Có $$8045$$ điểm trên mặt phẳng sao cho mọi tam giác tạo bởi $$3$$ điểm đều có diện tích nhỏ hơn $$1$$. Chứng minh rằng có ít nhất $$2012$$ điểm nằm trong hoặc trên cạnh của một tam giác có diện tích nhỏ hơn $$1$$.

**Lời giải.** Vì số tam giác là hữu hạn nên tồn tại tam giác $$ABC$$ có diện tích lớn nhất ($$S_{ABC} < 1$$). Qua $$A, B, C$$ lần lượt kẻ các đường thẳng $$d \parallel BC$$, $$d' \parallel AC$$, $$d'' \parallel AB$$. Cả $$8045$$ điểm đều nằm trong nửa mặt phẳng bờ $$d$$ chứa $$B, C$$ (nếu có điểm $$M$$ ở nửa mặt phẳng kia thì $$S_{MBC} > S_{ABC}$$, mâu thuẫn). Tương tự với $$d'$$ và $$d''$$, suy ra cả $$8045$$ điểm nằm trong hoặc trên cạnh tam giác $$DEF$$ tạo bởi $$d, d', d''$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art01-fig04.svg' | relative_url }}" alt="Tam giác DEF chia thành 4 tam giác có diện tích bằng nhau">
</figure>

Tam giác $$DEF$$ được chia thành $$4$$ tam giác bằng nhau là $$ABC, BCD, ACE, ABF$$, mỗi tam giác đều có diện tích bằng $$S_{ABC} < 1$$. Theo nguyên lý Dirichlet, có ít nhất một trong $$4$$ tam giác này chứa không ít hơn $$\left\lceil \dfrac{8045}{4} \right\rceil = 2012$$ điểm.

## II. Bài tập tham khảo thêm

**Bài 1.** Chứng minh rằng từ $$53$$ số tự nhiên bất kỳ luôn chọn được $$27$$ số có tổng chia hết cho $$27$$.

**Bài 2.** Cho $$2021$$ số tự nhiên bất kỳ. Chứng minh rằng có một số chia hết cho $$2021$$ hoặc một số số có tổng chia hết cho $$2021$$.

**Bài 3** *(Thi HSG lớp 9, phòng GD&ĐT Từ Liêm, Hà Nội, năm học 2021–2022).* Có $$75$$ bóng đèn gồm $$30$$ bóng xanh, $$25$$ bóng đỏ và $$20$$ bóng vàng. Mỗi lượt đổi màu hai bóng khác màu sang màu thứ ba. Hỏi tất cả các bóng có thể cùng một màu được không?

**Bài 4** *(Thi HSG lớp 9, THPT chuyên Hà Nội – Amsterdam, năm học 2021–2022).* Có ba đống sỏi gồm $$2020, 2021$$ và $$2022$$ viên. An và Bình luân phiên chọn hai đống có số sỏi là $$a, b$$ rồi bớt ở mỗi đống $$(a, b) = \gcd(a, b)$$ viên sỏi. Ai làm hết một đống trước thì thắng. An đi trước; chứng minh Bình có chiến thuật thắng.

**Bài 5** *(Thi HSG lớp 9, Sở GD&ĐT Lạng Sơn, năm học 2024–2025).* Trên bảng ô vuông $$8 \times 8$$, điền vào mỗi ô một số nguyên dương không vượt quá $$8$$ sao cho hai số ở hai ô chung cạnh hoặc chung đỉnh nguyên tố cùng nhau. Chứng minh tồn tại một số xuất hiện ít nhất $$11$$ lần.

**Bài 6** *(Thi HSG lớp 9, Sở GD&ĐT Bắc Ninh, năm học 2021–2022).* Cho đường tròn tâm $$(O)$$. Bước $$1$$: ghi số $$1$$ ở hai đầu mút một đường kính. Bước $$2$$: ghi số $$2$$ ở điểm chính giữa mỗi cung tạo bởi đường kính đó. Bước $$3$$: ở điểm chính giữa mỗi cung mới lại ghi tổng hai số ở hai đầu mút của cung đó. Cứ tiếp tục như vậy, hỏi sau $$2021$$ bước, tổng các số được ghi trên đường tròn là bao nhiêu?

**Bài 7** *(Thi HSG lớp 9, Sở GD&ĐT Sóc Trăng, năm học 2024–2025).* Trên bàn có $$2026$$ tấm thẻ đánh số từ $$1$$ đến $$2026$$. An và Bình luân phiên lấy mỗi lượt $$1$$ thẻ cho đến hết. Ai có tổng các số trên thẻ là số chẵn thì thắng. Nếu An đi trước thì ai có chiến thuật thắng và chiến thuật đó là gì?

**Bài 8** *(Thi HSG lớp 9, Sở GD&ĐT Ninh Bình, năm học 2024–2025).* Trên bảng viết số nguyên dương $$n \ge 3$$. Lâm và Ngân luân phiên xóa một số trên bảng và thay bằng hai số nguyên dương có tổng bằng nó. Người thắng là người kết thúc lượt mà trên bảng chỉ còn các số $$1$$ hoặc $$2$$. Lâm đi trước.
a) Chứng minh Lâm có chiến thuật thắng với $$n = 6$$ và Ngân có chiến thuật thắng với $$n = 7$$.
b) Chứng minh Ngân có chiến thuật thắng với $$n = 2025$$.
