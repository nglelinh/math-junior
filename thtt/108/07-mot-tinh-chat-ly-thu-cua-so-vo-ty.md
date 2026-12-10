---
layout: thtt_article
title: "Một tính chất lý thú của số vô tỷ"
slug: "07-mot-tinh-chat-ly-thu-cua-so-vo-ty"
section: "Tìm hiểu sâu thêm toán học phổ thông"
category: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Thanh"
issue: 108
month: "5–6"
year: 1979
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/108/07-mot-tinh-chat-ly-thu-cua-so-vo-ty/
prev_url: /thtt/108/06-phuong-trinh-dai-so-va-ung-dung-chung-minh-so-vo-ti/
next_url: /thtt/108/08-thanh-tich-doan-viet-nam-imo-21/
---

Vừa qua chúng tôi đã gặp một bài toán như sau: Cho $\alpha$ là một số vô tỷ. Hỏi rằng tập hợp các phần thập phân

$$\{k\alpha\} = k\alpha - [k\alpha]; \qquad k = 1, 2, 3, \dots$$

có trù mật trên đoạn $[0, 1]$ hay không? Nói cách khác, có phải với bất kỳ điểm $x$ nào thuộc $[0, 1]$ và bất kỳ số $\varepsilon > 0$ nào cũng đều tìm được số tự nhiên $k$ sao cho $x - \varepsilon < \{k\alpha\} < x + \varepsilon$ hay không?

Chúng tôi đã giải được bài toán, cụ thể là đã chứng minh được tập hợp các số $\{k\alpha\}$ trù mật trên đoạn $[0, 1]$. Kết quả đó là một tính chất lý thú của số vô tỷ. Tính chất này không có ở số hữu tỷ, vì nếu $\alpha = p/q$ với $p, q$ là các số tự nhiên thì với bất kỳ số tự nhiên $k$ nào, $\{k\alpha\}$ cũng chỉ nhận một trong $q$ giá trị:

$$0, \quad \{\alpha\}, \quad \{2\alpha\}, \quad \dots, \quad \{(q - 1)\alpha\}.$$

Sau đây chúng tôi xin giới thiệu với các bạn cách chứng minh tính chất nêu trên của số vô tỷ. Để cho gọn ta gọi tính chất đó là *tính chất $T$*. Trước hết ta chứng minh một mệnh đề:

## Mệnh đề và chứng minh tính chất $T$

**Mệnh đề.** Cho $\alpha$ là một số vô tỷ. Với một số tự nhiên $n$ tùy ý, bao giờ cũng tìm được số tự nhiên $k_n$ sao cho $\{k_n \alpha\} < 1/2^n$.

*Chứng minh.* Hiển nhiên mệnh đề đúng với $n = 0$ ($k_0$ là một số tự nhiên lấy tùy ý). Giả sử mệnh đề đã đúng với $n = m$, ta chứng minh mệnh đề cũng sẽ đúng với $n = m + 1$.

Mệnh đề đúng với $n = m$ tức là tồn tại $k_m$ sao cho $\{k_m \alpha\} < 1/2^m$.

Nếu $\{k_m \alpha\} < 1/2^{m+1}$ thì chỉ việc lấy $k_{m+1} = k_m$ là có $\{k_{m+1} \alpha\} < 1/2^{m+1}$.

Ta xét trường hợp $\{k_m \alpha\} > 1/2^{m+1}$. Xét dãy $\{i k_m \alpha\}$, $i = 1, 2, 3, \dots$ Chú ý là $\{i k_m \alpha\} = \{i\{k_m \alpha\}\}$, nên dãy này chia được thành từng đoạn sao cho trong mỗi đoạn thì các phần tử lập thành cấp số cộng tiến công sai là $\{k_m \alpha\}$. Phần tử thứ $i_1$ thỏa mãn

$$(i_1 - 1)\{k_m \alpha\} < 1 < i_1 \{k_m \alpha\}$$

có $\{i_1 k_m \alpha\} = i_1 \{k_m \alpha\} - 1 < i_1 \{k_m \alpha\} - (i_1 - 1)\{k_m \alpha\} = \{k_m \alpha\}$, tức là $\{i_1 k_m \alpha\} < \{k_m \alpha\}$.

Nếu $\{i_1 k_m \alpha\} < 1/2^{m+1}$ thì lấy $k_{m+1} = i_1 k_m$.

Nếu $\{i_1 k_m \alpha\} > 1/2^{m+1}$ thì tiếp tục xét dãy trên.

Dễ nhận xét thấy rằng:

$$\{k_m \alpha\} - \{i_1 k_m \alpha\} = \{2 k_m \alpha\} - \{(i_1 + 1) k_m \alpha\} = \dots = \{i_1 k_m \alpha\} - \{(2i_1 - 1) k_m \alpha\}.$$

Đặt $i_1 - 1 = d$ thì đẳng thức trên trở thành:

$$\{k_m \alpha\} - \{(1 + d) k_m \alpha\} = \{(1 + d) k_m \alpha\} - \{(1 + 2d) k_m \alpha\}.$$

Nhận xét tương tự như vậy, ta có dãy

$$\{k_m \alpha\}, \quad \{(1 + d) k_m \alpha\}, \quad \{(1 + 2d) k_m \alpha\}, \quad \{(1 + 3d) k_m \alpha\}, \dots$$

là một cấp số cộng lùi (đối của công sai bằng $\{k_m \alpha\} - \{i_1 k_m \alpha\} < 1/2^{m+1}$ vì bằng hiệu của hai số cùng nằm trong khoảng $(1/2^{m+1}, 1/2^m)$). Vì vậy phải có ít nhất một phần tử của dãy nhỏ hơn $1/2^{m+1}$: giả sử đó là phần tử $\{(1 + ud) k_m \alpha\}$, ta lấy $k_{m+1} = (1 + ud) k_m$.

Vậy bao giờ cũng tìm được $k_{m+1}$ sao cho $\{k_{m+1} \alpha\} < 1/2^{m+1}$, mệnh đề đúng với $n = m + 1$ (đpcm).

*Chứng minh tính chất $T$.* Bây giờ giả sử cho trước $\varepsilon$ là một số dương nhỏ tùy ý, bao giờ cũng tìm được số tự nhiên $n$ sao cho $1/2^n < \varepsilon$. Với số $n$ như vậy, ta chọn số tự nhiên $k_n$ sao cho $\{k_n \alpha\} < 1/2^n$ (chọn được nhờ kết quả của mệnh đề trên). Chia khoảng $(0, 1)$ thành $2^n$ khoảng bằng nhau thì trong mỗi khoảng đều có ít nhất một phần tử của dãy $\{i k_n \alpha\}$, $i = 1, 2, \dots$ Với $x$ là điểm bất kỳ thuộc $[0, 1]$ thì khoảng $(x - \varepsilon, x + \varepsilon)$ bao giờ cũng bao trong nó ít nhất một khoảng nói trên, tức là bao giờ cũng có trong nó ít nhất một phần tử của dãy $\{i k_n \alpha\}$, giả sử đó là phần tử $\{i_0 k_n \alpha\}$.

Tóm lại là bao giờ cũng tìm được số tự nhiên $k = i_0 k_n$ sao cho:

$$x - \varepsilon < \{k\alpha\} < x + \varepsilon.$$

## Vài ví dụ ứng dụng tính chất $T$

**Bài toán 1.** Chứng minh rằng với bất kỳ $x$ và bất kỳ $\varepsilon > 0$ đều tồn tại *vô số số tự nhiên* $n$ sao cho:

$$s_{xn} = |\sin x - \sin n| + |\cos x - \cos n| < \varepsilon.$$

*Lời giải.* Vì $x$ và $\varepsilon > 0$ có thể thay đổi tùy ý nên bài toán 1 tương đương với việc chứng minh rằng với mỗi $x$ và $\varepsilon > 0$ cho trước (bất kỳ) bao giờ cũng tồn tại *ít nhất một số tự nhiên* $n$ sao cho $s_{xn} < \varepsilon$ (các bạn tự lý giải tại sao!).

Lấy $2\pi$ là $1$ đơn vị mới. Khi đó $1$ radian sẽ là số vô tỷ (theo đơn vị mới). Áp dụng tính chất $T$, ta thấy rằng với mỗi $x$ và $\delta > 0$ cho trước, bao giờ cũng tồn tại số tự nhiên $n$ sao cho $|\{x\}' - \{n\}'| < \delta$, trong đó $\{a\}'$ là phần thập phân của số $a$ tính theo đơn vị mới (tức $2\pi$).

Mặt khác ta có:

$$s_{xn} = |\sin\{x\}' - \sin\{n\}'| + |\cos\{x\}' - \cos\{n\}'| \le 4\left|\sin\frac{\{x\}' - \{n\}'}{2}\right|.$$

Do đó muốn có $s_{xn} < \varepsilon$ thì chỉ việc chọn $\delta$ sao cho $\left|\sin\dfrac{\{x\}' - \{n\}'}{2}\right| < \varepsilon/4$ (điều này làm được vì $\sin a \to 0$ khi $a \to 0$).

**Bài toán 2.** Cho $f(x)$, $g(x)$ là hai hàm số liên tục và tuần hoàn trên $(-\infty, +\infty)$. Chứng minh rằng nếu $\lim_{x \to +\infty}[f(x) - g(x)] = 0$ thì $f(x) = g(x)$ với mọi $x$. (Hàm số $\varphi(x)$ gọi là liên tục nếu với mọi $x$ ta đều có $\lim_{y \to x} \varphi(y) = \varphi(x)$.)

*Lời giải.* Trước hết xét trường hợp $f$ và $g$ có cùng chu kỳ $\tau$. Rõ ràng khi đó $f(x) = g(x)$ với mọi $x$ vì nếu tồn tại điểm $x_0$ mà ở đó $f(x_0) - g(x_0) = c \ne 0$ thì lấy $x_n = x_0 + n\tau$, $n = 1, 2, \dots$, ta sẽ có $x_n \to +\infty$ khi $n \to \infty$ và mặc dù vậy $f(x_n) - g(x_n) = c$ với mọi $n$, trái với giả thiết.

Giả sử $f$ và $g$ có chu kỳ tương ứng là $\tau_f$, $\tau_g$ và tỷ số $\tau_f/\tau_g = p/q$ là một số hữu tỷ ($p, q$ tự nhiên). Khi đó $p\tau_g = q\tau_f = \tau$ sẽ là chu kỳ chung của cả $f$ lẫn $g$ và ta trở lại trường hợp đầu.

Giả sử $\tau_f : \tau_g = \alpha$ là một số vô tỷ và tồn tại điểm $x_0 \in [0, \tau_g]$ mà ở đó $f(x_0) - g(x_0) = c \ne 0$. Lấy $\tau_g$ là $1$ đơn vị mới. Khi đó $\tau_f$ tính theo đơn vị mới sẽ là một số vô tỷ. Chọn một dãy số dương $\delta_n > 0$ ($n = 1, 2, \dots$), $\delta_n \to 0$ khi $n \to \infty$. Theo tính chất $T$, với mỗi $n$ ta có số tự nhiên $k_n$ sao cho $\{k_n \tau_f\}' < \delta_n$ ($\{a\}'$ là phần thập phân của số $a$ theo đơn vị mới), tức là tồn tại số tự nhiên $l_n$ để $0 < s_n = k_n \tau_f - l_n \tau_g < \delta_n$. Đặt $x_n = x_0 + l_n \tau_g$, $n = 1, 2, \dots$ Rõ ràng $x_n \to +\infty$ khi $n \to \infty$. Mặt khác vì $s_n \to 0$ khi $n \to \infty$ nên:

$$f(x_n) - g(x_n) = f(x_0 + l_n \tau_g) - g(x_0 + l_n \tau_g) = f(x_0 + k_n \tau_f - s_n) - g(x_0) = f(x_0 - s_n) - g(x_0) \to f(x_0) - g(x_0) = c \ne 0$$

khi $n \to \infty$.

Điều này trái với giả thiết $\lim_{n \to \infty}[f(x_n) - g(x_n)] = 0$.

Do đó ta có $f(x) = g(x)$ với mọi $x \in [0, \tau_g]$. Vì những lập luận trên vẫn đúng nếu lấy điểm $0$ là bất kỳ điểm nào có dạng $l\tau_g$, $l$ là số tự nhiên, nên ta kết luận $f(x) = g(x)$ với mọi $x \in (-\infty, +\infty)$.

---

Các bạn thân mến!

Trên đây là một vài ứng dụng của tính chất $T$. Chúng tôi hy vọng rằng tính chất $T$ sẽ giúp các bạn tìm ra nhiều điều lý thú khác. Để kết thúc bài viết này, chúng tôi xin lưu ý các bạn là không có một tính chất nào «mạnh» hơn tính chất $T$, ví dụ không thể chứng minh rằng tập $K_\alpha$ các số $\{k\alpha\}$ phủ đầy tập $K$ tất cả các số vô tỷ trên đoạn $[0, 1]$ (tức là bất kỳ điểm $x$ vô tỷ nào thuộc đoạn $[0, 1]$ cũng tìm được số tự nhiên $k$ để $\{k\alpha\} = x$). Bởi vì, nếu bạn nào đã làm quen với lý thuyết tập hợp, chắc các bạn thấy $K_\alpha$ có lực lượng đếm được, mà $K$ thì có lực lượng continuum (lớn hơn lực lượng đếm được) — hai tập hợp có lực lượng khác nhau sẽ không thể trùng nhau. Các bạn cũng có thể thấy thêm rằng $K_\alpha \cap K_\beta \ne \emptyset$ khi và chỉ khi $\alpha/\beta$ là hữu tỷ. Ngoài ra $\bigcup_{\alpha \in K} K_\alpha = K$.
