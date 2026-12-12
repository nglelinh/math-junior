---
layout: thtt_article
title: "Trò chơi bốc các vật"
slug: "06-tro-choi-boc-cac-vat"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Đặng Huy Ruận (GV ĐHKHTN, ĐHQG Hà Nội)"
issue: 433
month: "7"
year: 2013
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/433/06-tro-choi-boc-cac-vat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học sơ cấp — Trò chơi bốc các vật">
</figure>

Trên bàn có một hay nhiều đống vật với số lượng hữu hạn. Hai đấu thủ $A, B$ thực hiện trò chơi bốc các vật theo những quy tắc xác định và người bốc được vật cuối cùng sẽ chiến thắng (hoặc thua cuộc).

Nếu chỉ có một đống vật, thì trò chơi được gọi là *trò chơi đơn*, còn những trường hợp có nhiều đống vật, thì trò chơi được gọi là *trò chơi hợp*.

Bài viết này sẽ trình bày cách đi cho người đi trước luôn chiến thắng.

## I. TRÒ CHƠI ĐƠN

Giả sử có hai số nguyên dương $k$ và $n$, trong đó $k < n$ và $n$, $n - 1$ không chia hết cho $k + 1$.

### 1. Bài toán
Trên bàn có một đống gồm $n$ vật. Hai đấu thủ $A, B$ thực hiện trò chơi bốc các vật theo quy tắc sau:
- Người đi trước được xác định ngẫu nhiên (bằng gắp thăm hoặc gieo đồng tiền).
- Mỗi người đến lượt phải bốc ít nhất một vật và không được bốc quá $k$ vật.
- Người bốc được vật cuối cùng sẽ thắng cuộc (hoặc thua cuộc).

Hãy đưa ra cách bốc các vật giúp người đi trước chiến thắng, tức bốc được vật cuối cùng (hoặc không phải bốc vật cuối cùng).

### 2. Cách bốc các vật của người đi trước
- Vì $n$ không chia hết cho $k + 1$ thì $n = (k+1)q + r$ với $q, r \in \mathbb{N}^*$ và $1 \le r \le k$.

Giả sử $A$ là người được đi trước và người chiến thắng là người bốc được vật cuối cùng thì lần đầu tiên đấu thủ $A$ phải bốc $r$ vật, để số vật còn lại trên bàn là $(k+1)q$.

Sau đó cứ mỗi lần đấu thủ $B$ bốc $s$ ($1 \le s \le k$) vật, thì tiếp theo đấu thủ $A$ bốc $k + 1 - s$ vật, nên số vật còn lại trên bàn sau khi $A$ bốc vẫn chia hết cho $k + 1$.

Tiếp tục quá trình bốc các vật này theo cách trên, sau khi đấu thủ $A$ bốc $q$ lần thì trên bàn còn đúng $k + 1$ vật, nhưng đến lượt mình đấu thủ $B$ phải bốc ít nhất $1$ vật và không được bốc quá $k$ vật, nên sau khi đấu thủ $B$ bốc lần cuối cùng trên bàn còn số vật không nhỏ hơn $1$ và không vượt quá $k$. Khi đó đấu thủ $A$ bốc nốt số vật này và thắng cuộc.

- Đối với trường hợp người $A$ được đi trước chiến thắng khi không phải bốc vật cuối cùng thì người $A$ ở lần đầu bốc số lượng vật bằng số dư nhận được khi chia $n - 1$ cho $k + 1$. Các lần sau bốc số vật sao cho cộng với số vật người $B$ vừa bốc trước đó đúng bằng $k + 1$.

## II. TRÒ CHƠI HỢP

### 1. Tổng digit
Kí hiệu $[m]_{(2)}$ hay gọi "$m$ theo modul 2" là số dư (bằng $0$ hay bằng $1$) khi chia số nguyên $m$ cho $2$.

Giả sử có $n$ số nguyên không âm $a_1, a_2, \dots, a_k, \dots, a_n$. Mỗi số $a_k$ đều có biểu diễn nhị phân

$$a_k = 2^0 c_k^0 + 2^1 c_k^1 + \dots + 2^i c_k^i + \dots + 2^s c_k^s = (c_k^0, c_k^1, \dots, c_k^i, \dots, c_k^s) \quad (1 \le k \le n).$$

**Định nghĩa.** Vectơ

$$a = \left(\left[\sum_{k=1}^n c_k^0\right]_{(2)}, \left[\sum_{k=1}^n c_k^1\right]_{(2)}, \dots, \left[\sum_{k=1}^n c_k^i\right]_{(2)}, \dots, \left[\sum_{k=1}^n c_k^s\right]_{(2)}\right)$$

được gọi là *tổng digit* của $n$ số không âm $a_1, a_2, \dots, a_n$, đồng thời kí hiệu bằng

$$a = a_1 \dot{+} a_2 \dot{+} \dots \dot{+} a_k \dot{+} \dots \dot{+} a_{n-1} \dot{+} a_n.$$

**★ Thí dụ.** *Hãy tính các tổng digit $3 \dot{+} 7$, $5 \dot{+} 9 \dot{+} 11$.*

**Lời giải.** Do $3, 5, 7, 9, 11$ có dạng khai triển nhị phân như sau:
$3 = (1, 1, 0)$; $5 = (1, 0, 1, 0)$; $7 = (1, 1, 1)$; $9 = (1, 0, 0, 1)$; $11 = (1, 1, 0, 1)$.

Nên

$$3 \dot{+} 7 = [(1, 1, 0) + (1, 1, 1)]_{(2)} = ([1+1]_{(2)}, [1+1]_{(2)}, [0+1]_{(2)}) = (0, 0, 1).$$

$$5 \dot{+} 9 \dot{+} 11 = [(1, 0, 1, 0) + (1, 0, 0, 1) + (1, 1, 0, 1)]_{(2)} = ([1+1+1]_{(2)}, [0+0+1]_{(2)}, [1+0+0]_{(2)}, [0+1+1]_{(2)}) = (1, 1, 1, 0). \blacksquare$$

### 2. Tổng digit theo vectơ modul
Giả sử $A = (a_1, a_2, \dots, a_i, \dots, a_n)$ là bộ gồm $n$ số nguyên không âm tùy ý và $S = (s_1, s_2, \dots, s_i, \dots, s_n)$ là bộ gồm $n$ số nguyên dương bất kì. Xét dãy gồm $n$ số nguyên không âm $U = (u_1, u_2, \dots, u_i, \dots, u_n)$ mà $a_i \equiv u_i \pmod{s_i}$ ($1 \le i \le n$).

**Định nghĩa.** Tổng digit $u_1 \dot{+} u_2 \dot{+} \dots \dot{+} u_i \dot{+} \dots \dot{+} u_n$ được gọi là *tổng digit của bộ $A$ theo vectơ modul $S$*, đồng thời kí hiệu bằng $T(A, S)$, tức là

$$T(A, S) = u_1 \dot{+} u_2 \dot{+} \dots \dot{+} u_i \dot{+} \dots \dot{+} u_n.$$

**★ Thí dụ.** *Cho bộ số nguồn $A = (5, 9, 13, 17)$ và bộ số nguyên $S = (2, 3, 5, 6)$. Hãy tính tổng digit của bộ $A$ theo vectơ modul $S$, tức là tính $T(A, S)$.*

**Lời giải.**
1) Tính các modul tương ứng: $5 \equiv 1 \pmod{2}$; $9 \equiv 0 \pmod{3}$; $13 \equiv 3 \pmod{5}$; $17 \equiv 5 \pmod{6}$.
2) Tính tổng digit của các phần dư:

$$1 \dot{+} 0 \dot{+} 3 \dot{+} 5 = [(1, 0, 0) + (0, 0, 0) + (1, 1, 0) + (1, 0, 1)]_{(2)} = ([1+0+1+1]_{(2)}, [0+0+1+0]_{(2)}, [0+0+0+1]_{(2)}) = (1, 1, 1).$$

Vậy $T(A, S) = (1, 1, 1)$. $\blacksquare$

### 3. Bài toán
Trên bàn có $n$ đống vật với số lượng tương ứng $k_1, k_2, \dots, k_{i-1}, k_i, k_{i+1}, \dots, k_n$ ($k_i \in \mathbb{N}^*$).

Hai đấu thủ $A, B$ thực hiện trò chơi bốc các vật theo các nguyên tắc sau:
- Người đi trước được xác định ngẫu nhiên (bằng gieo đồng tiền hoặc gắp thăm).
- Mỗi người đến lượt chỉ được bốc ở một trong những đống vật, phải bốc ít nhất $1$ vật và nếu bốc ở đống thứ $i$ ($1 \le i \le n$) thì không được bốc quá $m_i$ vật ($1 \le m_i \le k_i$).
- Người bốc được vật cuối cùng sẽ thắng cuộc.

Tìm điều kiện và nêu cách bốc vật để người đi trước luôn thắng cuộc.

### 4. Cách bốc các vật của người đi trước chiến thắng
Kí hiệu bộ số lượng của tất cả $n$ đống vật bằng $Q$:

$$Q = (k_1, k_2, \dots, k_{i-1}, k_i, k_{i+1}, \dots, k_n) \quad \text{và} \quad S = (m_1+1, m_2+1, \dots, m_{i-1}+1, m_i+1, m_{i+1}+1, \dots, m_n+1).$$

Đối với mỗi đống thứ $i$ ($1 \le i \le n$) tính $k_i \equiv s_i \pmod{m_i+1}$ ($s_i$ là số dư nhận được khi chia $k_i$ cho $m_i+1$). Và tính tổng digit của bộ $Q$ theo vectơ modul $S$:

$$T(Q, S) = s_1 \dot{+} s_2 \dot{+} \dots \dot{+} s_{i-1} \dot{+} s_i \dot{+} s_{i+1} \dot{+} \dots \dot{+} s_n.$$

Nếu $T(Q, S) \ne 0$ (kí hiệu $0 := (\underbrace{0, 0, \dots, 0}_{n \text{ số } 0})$) thì người đi trước sẽ thắng cuộc. Giả sử đấu thủ $A$ đi trước, thì đấu thủ $A$ thực hiện bước thứ nhất: Bốc ở đống $i$ ($1 \le i \le n$) nào đó số lượng vật cho phép, tức không vượt quá $m_i$, để số lượng vật còn lại tại đó là $k'_i$, sao cho

$$Q' = (k_1, k_2, \dots, k_{i-1}, k'_i, k_{i+1}, \dots, k_n)$$

để $T(Q', S) = 0$.

Đến lượt mình đấu thủ $B$ chỉ có thể bốc tại một đống nào đó trong bộ $Q'$ và phải bốc số vật trong phạm vi cho phép.

Kí hiệu bộ số lượng các đống sau khi đấu thủ $B$ bốc bằng $R$. Khi đó $T(R, S) \ne 0$, nên đến lượt mình đấu thủ $A$ phải bốc ở đống thứ $t$ ($1 \le t \le n$) nào đó với số lượng không vượt quá $m_t$, để bộ số lượng $R'$ có $T(R', S) = 0$.

Tiếp tục thực hiện quy trình bốc vật tương tự như trên đấu thủ $A$ sẽ bốc được vật cuối cùng và chiến thắng.

**★ Thí dụ.** *Trên bàn có ba đống bi với số lượng tương ứng là $5$ viên, $8$ viên và $11$ viên. Hai bạn Anh và Việt thực hiện trò chơi bốc bi theo nguyên tắc sau:*
1) *Người đi đầu được xác định bằng gieo đồng tiền.*
2) *Mỗi người đến lượt chỉ được bốc ở một trong những đống còn bi, phải bốc ít nhất $1$ viên và:*
   - *Nếu bốc ở đống thứ nhất, thì không được bốc quá $2$ viên,*
   - *Nếu bốc ở đống thứ hai, thì không được bốc quá $3$ viên,*
   - *Nếu bốc ở đống thứ ba, thì không được bốc quá $4$ viên.*
3) *Người bốc được viên cuối cùng sẽ thắng cuộc.*

*Hỏi nếu bạn Việt được đi trước, thì bạn đó phải có cách bốc bi như thế nào để đảm bảo thắng cuộc?*

**Lời giải.** Kí hiệu bộ số lượng các bi bằng $A_0$, tức là $A_0 = (5, 8, 11)$ và $S = (2+1, 3+1, 4+1) = (3, 4, 5)$.

Do $5 \equiv 2 \pmod{3}$, $8 \equiv 0 \pmod{4}$, $11 \equiv 1 \pmod{5}$, nên

$$T(A_0, S) = 2 \dot{+} 0 \dot{+} 1 = [(0, 1) + (0, 0) + (1, 0)]_{(2)} = ([0+0+1]_{(2)}, [1+0+0]_{(2)}) = (1, 1) \ne (0, 0).$$

- **Lần đầu tiên** bạn Việt phải bốc $1$ viên ở đống bi thứ nhất và khi đó bộ số lượng các đống bi còn lại là $A_1 = (4, 8, 11)$. Do $4 \equiv 1 \pmod{3}$, $8 \equiv 0 \pmod{4}$, $11 \equiv 1 \pmod{5}$, nên $T(A_1, S) = 1 \dot{+} 0 \dot{+} 1 = [(1, 0) + (0, 0) + (1, 0)]_{(2)} = (0, 0)$.
- Đến lượt bạn Anh, chẳng hạn bạn đó bốc $4$ viên ở đống thứ ba. Khi đó bộ số lượng còn lại là $A_2 = (4, 8, 7)$. Do $4 \equiv 1 \pmod{3}$, $8 \equiv 0 \pmod{4}$, $7 \equiv 2 \pmod{5}$, nên $T(A_2, S) = 1 \dot{+} 0 \dot{+} 2 = [(1, 0) + (0, 0) + (0, 1)]_{(2)} = (1, 1) \ne (0, 0)$.
- **Lần thứ hai** bạn Việt phải bốc $1$ viên hoặc ở đống thứ hai hoặc ở đống thứ ba. Chẳng hạn, bạn Việt bốc $1$ viên thuộc đống thứ ba, nên bộ số lượng còn lại tương ứng là $A_3 = (4, 8, 6)$. Do $4 \equiv 1 \pmod{3}$, $8 \equiv 0 \pmod{4}$, $6 \equiv 1 \pmod{5}$, nên $T(A_3, S) = 1 \dot{+} 0 \dot{+} 1 = [(1, 0) + (0, 0) + (1, 0)]_{(2)} = (0, 0)$.
- Đến lượt bạn Anh, chẳng hạn bạn đó bốc $2$ viên ở đống thứ hai. Khi đó bộ số lượng còn lại là $A_4 = (4, 6, 6)$. Do $4 \equiv 1 \pmod{3}$, $6 \equiv 2 \pmod{4}$, $6 \equiv 1 \pmod{5}$, nên $T(A_4, S) = 1 \dot{+} 2 \dot{+} 1 = [(1, 0) + (0, 1) + (1, 0)]_{(2)} = (0, 1)$.
- **Lần thứ ba**, bạn Việt bốc hoặc $2$ viên ở đống thứ hai hoặc $3$ viên ở đống thứ ba. Chẳng hạn, bạn Việt bốc $2$ viên ở đống thứ hai. Khi đó bộ số lượng còn lại là $A_5 = (4, 4, 6)$. Do $4 \equiv 1 \pmod{3}$, $4 \equiv 0 \pmod{4}$, $6 \equiv 1 \pmod{5}$, nên $T(A_5, S) = 1 \dot{+} 0 \dot{+} 1 = (0, 0)$.
- Đến lượt bạn Anh, chẳng hạn bạn đó bốc $2$ viên ở đống thứ nhất. Khi đó bộ số lượng còn lại là $A_6 = (2, 4, 6)$. Do $2 \equiv 2 \pmod{3}$, $4 \equiv 0 \pmod{4}$, $6 \equiv 1 \pmod{5}$, nên $T(A_6, S) = 2 \dot{+} 0 \dot{+} 1 = [(0, 1) + (0, 0) + (1, 0)]_{(2)} = (1, 1)$.
- **Lần thứ tư**, bạn Việt bốc hoặc $1$ viên ở đống thứ nhất hoặc $1$ viên ở đống thứ hai. Chẳng hạn, em Việt bốc $1$ viên ở đống thứ hai. Khi đó bộ số lượng còn lại là $A_7 = (2, 3, 6)$. Do $2 \equiv 2 \pmod{3}$, $3 \equiv 3 \pmod{4}$, $6 \equiv 1 \pmod{5}$, nên $T(A_7, S) = 2 \dot{+} 3 \dot{+} 1 = (0, 0)$.
- Đến lượt mình, chẳng hạn bạn Anh bốc $4$ viên ở đống thứ ba, nên bộ số lượng còn lại là $A_8 = (2, 3, 2)$. Do $2 \equiv 2 \pmod{3}$, $3 \equiv 3 \pmod{4}$, $2 \equiv 2 \pmod{5}$, nên $T(A_8, S) = 2 \dot{+} 3 \dot{+} 2 = (1, 1) \ne (0, 0)$.
- **Lần thứ năm**, bạn Việt bốc cả $3$ viên của đống thứ hai. Khi đó số lượng còn lại là $A_9 = (2, 0, 2)$. Có $T(A_9, S) = 2 \dot{+} 0 \dot{+} 2 = (0, 0)$.
- Đến lượt mình, chẳng hạn em Anh bốc cả $2$ viên của đống thứ nhất, nên bộ số lượng còn lại là $A_{10} = (0, 0, 2)$, nên $T(A_{10}, S) = 0 \dot{+} 0 \dot{+} 2 = (0, 1) \ne (0, 0)$.
- **Lần thứ sáu** bạn Việt bốc nốt cả $2$ viên của đống thứ ba và thắng cuộc.
