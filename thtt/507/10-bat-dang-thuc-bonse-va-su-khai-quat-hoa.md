---
layout: thtt_article
title: "Bất đẳng thức Bonse và sự khái quát hóa"
slug: 10-bat-dang-thuc-bonse-va-su-khai-quat-hoa
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 507
month: "09"
year: 2019
magazine_pages: "39–42"
pages: [43, 44, 45, 46]
lang: vi
permalink: /thtt/507/10-bat-dang-thuc-bonse-va-su-khai-quat-hoa/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-ban-co-biet.webp' | relative_url }}" alt="Mục Bạn có biết?">
</figure>

Bất đẳng thức Bonse và sự khái quát hóa:

$$p_{n+1}^2 < p_1 \cdot p_2 \cdots p_n \qquad (1)$$

trong đó $p_i$ là số nguyên tố thứ $i$.

H. Bonse, khi còn là sinh viên, đã phát hiện ra một chứng minh khéo léo cho (1). Nó không chỉ tránh tất cả các phương pháp giải tích và các quá trình vô hạn đã được Tschebyscheff sử dụng, mà nó chỉ sử dụng các ý tưởng toán học rất đơn giản.

## §1. Ý tưởng cơ bản của chứng minh

Ý tưởng cơ bản của chứng minh tương tự như cách chứng minh của Euclid. Thay vì tạo thành biểu thức $N = p_1p_2 \dots p_n + 1$ hoặc $M = p_1p_2 \dots p_n - 1$ trong số $n$ số nguyên tố đầu tiên, chúng ta chỉ sử dụng $i$ số nguyên tố đầu tiên $p_1, \dots, p_i$ và tạo thành $p_i$ biểu thức:

$$\begin{aligned}
M_1 &= p_1p_2 \dots p_{i-1} \cdot 1 - 1, \\
M_2 &= p_1p_2 \dots p_{i-1} \cdot 2 - 1, \\
&\;\;\vdots \\
M_{p_i} &= p_1p_2 \dots p_{i-1} \cdot p_i - 1.
\end{aligned}$$

Như trong trường hợp biểu thức của Euclid, chúng ta cũng có thể khẳng định:

- **(a)** *Không có biểu thức $M_1, \dots, M_{p_i}$ nào chia hết cho bất kỳ số nguyên tố $p_1, p_2, \dots, p_{i-1}$ nào.*
- **(b)** *Có nhiều nhất là một trong các biểu thức này chia hết cho $p_i$.* Vì nếu có hai trong số các biểu thức này chia hết cho $p_i$, chẳng hạn $p_1p_2 \dots p_{i-1}x - 1$ và $p_1p_2 \dots p_{i-1}y - 1$, thì hiệu của chúng $p_1p_2 \dots p_{i-1}(x - y)$ cũng phải chia hết cho $p_i$. Vì $p_i$ không chia hết cho $(i - 1)$ số nguyên tố đầu tiên nào, nên nó phải là ước số của $(x - y)$. Nhưng $x$ và $y$ nằm trong số các số $1, 2, 3, 4, 5, \dots, p_i$, do đó, hiệu của chúng lớn nhất là $p_i - 1$, nhỏ hơn $p_i$. Do đó $p_i$ không thể là ước số của hiệu này, vì một số lớn hơn không thể là ước của một số nhỏ hơn. Chứng minh tương tự như vậy cho thấy chúng ta cũng có thể khẳng định:
- **(c)** *Nhiều nhất là một biểu thức chia hết cho $p_{i+1}$, nhiều nhất là một biểu thức chia hết cho $p_{i+2}$, ..., nhiều nhất là một biểu thức chia hết cho $p_n$.*

Bây giờ nếu số lượng các số $p_i, p_{i+1}, \dots, p_n$ ít hơn so với số các biểu thức $M_1, \dots, M_{p_i}$, nói cách khác, nếu chúng ta có

$$n - i + 1 < p_i \qquad (2)$$

thì có ít nhất một trong các biểu thức $M$ không chia hết cho bất kỳ số $p_i, p_{i+1}, \dots, p_n$ nào. Bước quan trọng này được suy ra trực tiếp từ (b) và (c). Nếu chúng ta gọi biểu thức cụ thể này là $M_h$, thì $M_h$ không chia hết cho bất kỳ số nguyên tố $p_1, \dots, p_n$ nào, vì (a) cho thấy nó không thể chia hết cho $p_1, \dots, p_{i-1}$.

Bước tiếp theo sau chứng minh của Euclid: $M_h$ là số nguyên tố hoặc nó có thể được xem là tích các thừa số nguyên tố. Tồn tại một số nguyên tố $p$ bằng $M_h$ hoặc $p$ là ước số của $M_h$. Vì $M_h$ không chia hết cho $p_1, \dots, p_n$, nên số nguyên tố $p$ này phải lớn hơn $p_n$. Số nguyên tố tiếp theo sau $p_n$ là $p_{n+1}$, do đó ta có $p_{n+1} \le p$. Ngoài ra, vì $p$ là ước số hoặc bằng $M_h$, nên ta có $p \le M_h$. Biểu thức lớn nhất trong tất cả các biểu thức $M$ là $M_{p_i}$, vì vậy chúng ta có thể xếp đặt các bất đẳng thức này lại với nhau để thu được

$$p_{n+1} \le M_{p_i} = p_1 \dots p_{i-1}p_i - 1 < p_1 \dots p_i.$$

Chúng ta có thể tóm tắt kết quả của chúng ta trong phát biểu: Nếu (2) là đúng, thì chúng ta có

$$p_{n+1} < p_1 \dots p_i \qquad (3).$$

## §2. Chọn chỉ số $i$ tối ưu

Từ cách chứng minh của Euclid ta suy ra $p_{n+1} < p_1 \dots p_n$. Số $i$ nhỏ hơn $n$, vì vậy vế bên phải đã bị giảm. Chúng ta phải chọn $i$ đủ lớn để số lượng số $p_i, \dots, p_n$, nghĩa là $n - i + 1$, nhỏ hơn số $p_i$ là số đầu tiên trong các số này.

Hãy lấy $n = 5$, để chúng ta xem xét 5 số nguyên tố $2, 3, 5, 7, 11$. Nếu chúng ta chọn $p_i = 3$, chúng ta có $i = 2$ và nhóm các số $p_i, \dots, p_n$ bao gồm $3, 5, 7, 11$ gồm $4$ số, không nhỏ hơn $p_i = 3$. Nếu chúng ta tăng $i$ lên $1$, đến $i = 3$, chúng ta có $p_i = 5$ và chỉ có $3$ số $5, 7, 11$. Vì $3 < 5$, nên đây là một lựa chọn phù hợp cho $i$.

Kết quả mà chúng ta sẽ chứng minh trong phần này là nếu $i$ được chọn càng nhỏ càng tốt, thỏa mãn điều kiện (2), thì chúng ta sẽ có

$$p_1 \dots p_i < p_{i+1} \dots p_n \qquad (4).$$

Điều này đúng với $n = 5$, kiểm tra bằng phép nhân: $2 \cdot 3 \cdot 5 < 7 \cdot 11$. Giá trị của $p_i$ tối ưu theo $n$ (in đậm):

- $n = 5$: $2, 3, \mathbf{5}, 7, 11$
- $n = 6$: $2, 3, \mathbf{5}, 7, 11, 13$
- $n = 7$: $2, 3, 5, \mathbf{7}, 11, 13, 17$
- $n = 8$: $2, 3, 5, \mathbf{7}, 11, 13, 17, 19$
- $n = 9$: $2, 3, 5, \mathbf{7}, 11, 13, 17, 19, 23$
- $n = 10$: $2, 3, 5, 7, \mathbf{11}, 13, 17, 19, 23, 29$
- $n = 11$: $2, 3, 5, 7, \mathbf{11}, 13, 17, 19, 23, 29, 31$
- $n = 12$: $2, 3, 5, 7, \mathbf{11}, 13, 17, 19, 23, 29, 31, 37$
- $n = 13$: $2, 3, 5, 7, \mathbf{11}, 13, 17, 19, 23, 29, 31, 37, 41$
- $n = 14$: $2, 3, 5, 7, \mathbf{11}, 13, 17, 19, 23, 29, 31, 37, 41, 43$
- $n = 15$: $2, 3, 5, 7, 11, \mathbf{13}, 17, 19, 23, 29, 31, 37, 41, 43, 47$

Mỗi lần $i$ tăng thêm $1$, số nguyên tố $p_i$ tăng ít nhất $2$ và điều này cho phép $i$ giữ nguyên cho $3$ giá trị tiếp theo của $n$. Nếu $p_i$ tăng hơn $2$, giá trị của $i$ không đổi đối với nhiều giá trị của $n$.

Với $n = 5$: $2 \cdot 3 \cdot 5 < 7 \cdot 11$ (5). Với $n = 6$: $2 \cdot 3 \cdot 5 < 7 \cdot 11 \cdot 13$ (6). Khi chuyển từ $n = 6$ sang $n = 7$, $i$ tăng từ $3$ lên $4$, ta cần chứng minh $2 \cdot 3 \cdot 5 \cdot 7 < 11 \cdot 13 \cdot 17$ (7). Bắt đầu từ (5), nhân vế trái với $7 \cdot 7$, vế phải với $13 \cdot 17$ (lớn hơn $7 \cdot 7$), ta thu được $2 \cdot 3 \cdot 5 \cdot 7 \cdot 7 < 7 \cdot 11 \cdot 13 \cdot 17$; giản ước một thừa số $7$ ở hai vế ta có (7). Lập luận này phụ thuộc vào thực tế là bất cứ khi nào $i$ tăng thì nó vẫn giữ nguyên cho ít nhất *hai* giá trị liên tiếp của $n$. Do đó, bất đẳng thức (4) luôn đúng với mọi $n = 5, 6, \dots$

## §3. Hoàn tất chứng minh (1)

Nếu chúng ta nhân cả hai vế của (4) với $p_1 \dots p_i$, chúng ta thu được $(p_1 \dots p_i)^2 < p_1 \dots p_n$ hay là

$$p_1 \dots p_i < \sqrt{p_1 \dots p_n} \qquad (8).$$

Điều này, kết hợp với (3), cho ta kết quả mong muốn (1) với $n = 5, 6, \dots$ Điều (1) cũng đúng với $n = 4$ được kiểm tra dễ dàng bằng cách nhân nó ra.

## §4. Bất đẳng thức mạnh hơn của Bonse

Bonse đã kéo dài suy luận của mình thêm một chút. Bất đẳng thức

$$p_{n+1} < \sqrt[3]{p_1 \dots p_n} \qquad (9)$$

với $n \ge 5$ *(chính xác là $n \ge 9$, như phát biểu ở Định lý 2)*, có thể chứng minh được bằng phương pháp tương tự. Điểm quyết định trong chứng minh thực tế là các giá trị của $i$ giữ nguyên cho 3 giá trị của $n$, và không chỉ trong 2 bước như trong chứng minh vừa hoàn thành.

## §5. Khái quát hóa của Pósa và Panaitopol

Vậy là với $p_n$ là số nguyên tố thứ $n$ thì Bonse đã chứng minh được:

- **Định lý 1 (Bonse):** *Với $n \ge 4$ thì $p_1 \dots p_n > p_{n+1}^2$.*
- **Định lý 2 (Bonse):** *Với $n \ge 9$ thì $p_1 \dots p_n > p_{n+1}^3$.*

Đương nhiên những bất đẳng thức này đã nhận được sự quan tâm của nhiều nhà lý thuyết số. L. Pósa (nhà toán học Hungary) đã chỉ ra rằng:

- **Định lý 3 (L. Pósa):** *Đối với mỗi số nguyên $k$, luôn tồn tại hằng số nguyên $c(k)$ sao cho $p_1 \dots p_n > p_{n+1}^k$ với tất cả $n \ge c(k)$.*

Sau đó định lý 3 đã được tổng quát hóa thêm bởi Laurențiu Panaitopol (Romania):

- **Định lý 4:** *Đối với $n \ge 2$, luôn có $p_1 \dots p_n > p_{n+1}^{n - \pi(n)}$ trong đó $\pi(n)$ biểu thị số lượng số nguyên tố nhỏ hơn hoặc bằng $n$.*

**Chứng minh Định lý 3.** Ta sẽ chứng minh một số Bổ đề cần thiết.

- **Bổ đề 5:** *Đối với $n > 4$, $p_n > 2n$.*
  *Chứng minh:* Đối với $n = 5$, $p_5 = 11 > 2 \cdot 5$. Giả sử đúng với $n$ ($p_n > 2n$); vì $n \ge 5$, $p_n$ là lẻ nên $p_n + 1$ là chẵn, không phải số nguyên tố. Do đó $p_{n+1} \ge p_n + 2 > 2n + 2 = 2(n + 1)$ (đpcm).

- **Bổ đề 6:** *Đối với $n \ge 1$, $p_1 \dots p_n > 2^{n-1} n!$ (với $n \ge 4$, kiểm tra trực tiếp cho $n = 1, 2, 3, 4$).*
  *Chứng minh:* Trước hết $p_1p_2p_3p_4 = 2 \cdot 3 \cdot 5 \cdot 7 = 210$. Từ Bổ đề 5, $p_i > 2i$ với $i \ge 5$. Như vậy $\prod_{i=5}^n p_i > \prod_{i=5}^n 2i = 2^{n-4}\dfrac{n!}{24}$. Bây giờ ta có:

  $$p_1 \dots p_n = p_1p_2p_3p_4 \cdot p_5 \dots p_n > 210 \cdot 2^{n-4}\frac{n!}{24} = 35 \cdot 2^{n-6} n! > 2^{n-1} n! \quad (\text{đpcm}).$$

- **Bổ đề 7:** *Dãy $u_n = \sqrt[n]{\dfrac{n!}{4}}$ là tăng nghiêm ngặt.*
  *Chứng minh:* Ta cần chứng minh $\sqrt[n]{\dfrac{n!}{4}} < \sqrt[n+1]{\dfrac{(n+1)!}{4}}$, hay $\left(\dfrac{n!}{4}\right)^{n+1} < \left(\dfrac{(n+1)!}{4}\right)^n \Leftrightarrow (n!)^n \cdot n! < 4(n!)^n(n + 1)^n \Leftrightarrow n! < 4(n + 1)^n$, điều hiển nhiên (đpcm).

- **Định lý 8 (Erdős, Bertrand):** *Đối với $n \ge 1$, luôn luôn tồn tại một số nguyên tố nằm giữa $n$ và $2n$.*

- **Bổ đề 9:** *Đối với mọi $n$, $p_n \le 2^n$. Đặc biệt đẳng thức xảy ra khi và chỉ khi $n = 1$, nếu không $p_n < 2^n$.*
  *Chứng minh:* Nếu $n = 1$, $p_1 = 2 = 2^1$. Ta biết $p_2 = 3 < 2^2$. Quy nạp theo $n$ nhờ Định lý 8: giả sử $p_n < 2^n$, ta có $p_{n+1} < 2p_n < 2^{n+1}$ (đpcm).

*Chứng minh định lý chính (Định lý 3):* Trường hợp $k \le 0$ là tầm thường. Xét $k > 0$. Sử dụng Bổ đề 9, ta có $p_{n+1}^k < 2^{(n+1)k}$. Mặt khác, theo Bổ đề 6, $p_1 \dots p_n > 2^{n-1} n!$. Do đó ta chỉ cần chứng minh tồn tại $n_0$ để $2^{n-1} n! > 2^{(n+1)k}$ với mọi $n \ge n_0$. Viết lại thành:

$$\frac{n!}{2} > \frac{2^{(n+1)k}}{2^n} = 2^{n(k-1)} \cdot 2^k \Leftrightarrow \sqrt[n]{\frac{n!}{2}} > 2^{k-1} \cdot 2^{\frac{k}{n}}.$$

Vì $2^{k-1}$ là hằng số và $2^{k/n}$ giảm khi $n$ tăng trong khi $\sqrt[n]{\dfrac{n!}{2}}$ tăng ra vô cực khi $n$ tăng, rõ ràng tồn tại $n_0$ nhỏ nhất sao cho bất đẳng thức đúng với tất cả $n \ge n_0$. Đó là đpcm.

*Bạn đọc thân mến!* Ta đã biết một chứng minh độc đáo của Bonse và sự mở rộng kèm một chứng minh đẹp cho kết quả của Bonse. Liệu kết quả trên còn có thể mở rộng theo hướng nào khác nữa không? Rất mong nhận được những kết quả mới từ các bạn trẻ yêu toán Việt Nam! *(Sưu tầm và tổng hợp từ Internet)*
