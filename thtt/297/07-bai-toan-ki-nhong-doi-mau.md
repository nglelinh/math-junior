---
layout: thtt_article
title: "Bài toán kì nhông đổi màu"
slug: "07-bai-toan-ki-nhong-doi-mau"
section: "Toán học và đời sống"
author: "Phan Thanh Quang (Tp. Hồ Chí Minh)"
issue: 297
month: "03"
year: 2002
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/297/07-bai-toan-ki-nhong-doi-mau/
---

Kì nhông là loài bò sát lưỡng cư đào hang sống ở các bãi cát, bờ biển. Ở một hòn đảo Ấn Độ Dương có một loài kì nhông đặc biệt, rất độc đáo. Chúng có ba màu: xám ($\text{X}$), nâu (hạt dẻ) ($\text{N}$), trắng nhạt ($\text{T}$). Điều thú vị là khi hai con cùng màu gặp nhau thì chúng giữ nguyên màu. Nếu hai con khác màu gặp nhau thì chúng đổi thành màu thứ ba. Ví dụ $2$ con màu xám và trắng gặp nhau thì chúng cùng đổi thành màu nâu.

Tại một thời điểm người ta đếm thấy có $45$ con kì nhông với các màu: $13\text{X}$, $15\text{N}$, $17\text{T}$.

**Bài toán đặt ra là:** Liệu sau một số lần gặp nhau giữa chúng, $45$ con kì nhông với các màu như trên có thể biến thành cùng một màu được không? Nếu được, thì màu gì? Nếu không, thì tại sao?

**Lời giải:**

Lúc đầu tiên: $X_0 = 13$, $N_0 = 15$, $T_0 = 17$.

Có ba trường hợp đơn giản nhất khi các con kì nhông gặp nhau để chúng đổi màu.

- *Kiểu $\alpha$:* $1$ xám gặp $1$ nâu thành trắng cả, nghĩa là $X$ bớt $1$, $N$ bớt $1$, $T$ thêm $2$, viết tắt là
$$\alpha : (X, N, T) \to (X - 1, N - 1, T + 2).$$
Tương tự có:
- *Kiểu $\beta$:* $(X, N, T) \to (X - 1, N + 2, T - 1)$.
- *Kiểu $\gamma$:* $(X, N, T) \to (X + 2, N - 1, T - 1)$.

Dễ thấy rằng thứ tự các kiểu gặp là không quan trọng: $\alpha\beta = \beta\alpha$ nghĩa là kết quả của hai kiểu gặp $\alpha$ rồi $\beta$ và $\beta$ rồi $\alpha$ là như nhau. Thật vậy:
- $(X, N, T) \xrightarrow{\alpha} (X - 1, N - 1, T + 2) \xrightarrow{\beta} (X - 2, N + 1, T + 1)$
- $(X, N, T) \xrightarrow{\beta} (X - 1, N + 2, T - 1) \xrightarrow{\alpha} (X - 2, N + 1, T + 1)$

Có thể kiểm tra để thấy rằng kết quả của các kiểu gặp nhau khác cũng vậy, nghĩa là $\alpha\gamma = \gamma\alpha$ và $\beta\gamma = \gamma\beta$.

Ta thử tìm mối liên hệ giữa các màu sau khi xảy ra một số cuộc gặp giữa các con kì nhông. Giả sử sau $a$ cuộc gặp kiểu $\alpha$, ta có
$$X' = X_0 - a; \quad N' = N_0 - a; \quad T' = T_0 + 2a.$$

Tiếp theo nếu có $b$ cuộc gặp kiểu $\beta$ ta có
$$X'' = X' - b = X_0 - a - b; \quad N'' = N_0 - a + 2b; \quad T'' = T_0 + 2a - b.$$

Tiếp theo nếu có $c$ cuộc gặp kiểu $\gamma$ ta có:
$$\begin{aligned}
X &= X_0 - a - b + 2c \\
N &= N_0 - a + 2b - c \\
T &= T_0 + 2a - b - c.
\end{aligned}$$

Suy ra sau $a + b + c$ lần gặp như thế có
$$N - X = N_0 - a + 2b - c - (X_0 - a - b + 2c) = 3(b - c) + N_0 - X_0.$$

Với $N_0 - X_0 = 2$ ta có:
$$N - X - 2 = \text{bội số của } 3.$$

- Nếu chúng có màu trắng cả thì $N = X = 0 \implies N - X - 2 = -2$ không phải bội số của $3$.
- Nếu chúng có màu xám cả thì $N = 0 \implies N - X - 2 = -45 - 2 = -47$ không phải bội số của $3$.
- Nếu chúng có màu nâu cả thì $X = 0 \implies N - X - 2 = 45 - 2 = 43$ không phải bội số của $3$.

Vậy với $13$ con xám, $15$ con nâu và $17$ con trắng thì không thể xảy ra trường hợp $45$ con cùng màu sau những lần gặp nhau được.

Các bạn hãy đi từ kết luận đến giả thiết để xét xem với những màu nào của $45$ con kì nhông thì sau nhiều lần gặp nhau chúng có thể có cùng một màu? Từ bài toán này bạn có nghĩ ra một trò chơi mới không?

Toán học đã minh họa và tôn vinh bàn tay kì diệu của thiên nhiên, mà người ta gọi là *sự sắp đặt vô song, huyền bí của Ông Trời* tạo nên một thế giới muôn hình, muôn vẻ.

*(Dựa theo bài của Jean Brette trong tạp chí Découverte 3/2000)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/photos/ki-nhong-minh-hoa.webp' | relative_url }}" alt="Minh họa loài kì nhông đổi màu">
</figure>
