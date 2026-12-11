---
layout: thtt_article
title: "Cấp số nhân với tần số các nốt nhạc"
slug: "08-cap-so-nhan-voi-tan-so-cac-not-nhac"
section: "Toán học và đời sống"
author: "Trịnh An Ninh (Hà Nội)"
issue: 267
month: "09"
year: 1999
magazine_pages: "10"
pages: "10"
lang: vi
permalink: /thtt/267/08-cap-so-nhan-voi-tan-so-cac-not-nhac/
---

Hệ âm hiện đại lấy chuẩn là tần số $440\,\text{Hz}$ cho âm **la** ở quãng 8 thứ nhất, còn âm **si, đô, rê, mi, ...** là bao nhiêu? — Tất cả nhờ vào "tai" của các nhạc công, nhạc sĩ. Họ theo thanh mẫu **la** (Diapason) lên dây la, rồi từ đó dùng "tai" để lên các dây khác. Khoảng cách giữa các âm là vài chục $\text{Hz}$, nên dùng tai thì làm sao tránh khỏi sự sai lệch vài $\text{Hz}$.

Bây giờ ta sẽ giúp các nhạc công, kể cả người không biết gì về âm nhạc có thể lên dây đàn đúng mà không dùng đến tai, chỉ dùng mắt thôi bằng cách nhìn đồng hồ chỉ tần số âm thanh.

Để giải quyết vấn đề này, ta hãy làm quen với khái niệm Thang âm. Trong đời sống, chiếc thang dùng để leo lên cao hoặc xuống thấp, gồm nhiều bậc thang. Trong âm nhạc cũng vậy, thang âm được lấy trong một quãng 8 với cách chia bậc bằng nhiều nốt. Mỗi dân tộc có một cách chia riêng nên có hàng trăm thang âm khác nhau, được các dân tộc lưu giữ bằng truyền miệng. Mãi đến thế kỉ 17, nhạc sĩ người Đức là Vecmaixtơ (1645–1706) mới tìm ra thang âm gồm 7 nốt **đô, rê, mi, fa, son, la, si**, với 12 bán cung trong một quãng 8 và ghi trên khuông nhạc bởi 5 dòng kẻ. Cách chia một quãng 8 ra bảy nốt gồm 12 bán cung gọi là *Thang âm bình quân* hay *Thang âm điều hòa*.

Bình quân là chia đều. Chia đều cái gì? Để hiểu khái niệm này, ta lại làm quen với khái niệm "Tỉ tần", là tỉ số tần số của 2 nốt nhạc cao và thấp.

Ví dụ:
$$\begin{cases} \text{la có tần số } 440\,\text{Hz} \\ \text{là có tần số } 220\,\text{Hz} \end{cases}$$
$\implies$ Tỉ tần của 2 nốt cùng âm gần nhau là $\dfrac{440}{220} = 2$.

Trong thang âm bình quân, người ta chia quãng 8 ra 12 phần (bán cung) sao cho tỉ tần của 2 nốt liên tiếp là bằng nhau ($= T$). Dấu `#` là dấu thăng lên 1 bán cung.

| Dãy nốt | đô | đô# | rê | rê# | mi | fa | fa# | son | son# | la | la# | si | đố |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tần số | $T_0$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $T_5$ | $T_6$ | $T_7$ | $T_8$ | $T_9$ | $T_{10}$ | $T_{11}$ | $T_{12}$ |

Tỉ tần của 2 nốt cách nhau 1 bán cung:
$$\frac{T_1}{T_0} = \frac{T_2}{T_1} = \frac{T_3}{T_2} = \dots = \frac{T_{11}}{T_{10}} = \frac{T_{12}}{T_{11}} = T \qquad (1)$$

Suy ra:
$$\frac{T_1}{T_0} \cdot \frac{T_2}{T_1} \cdot \frac{T_3}{T_2} \cdots \frac{T_{11}}{T_{10}} \cdot \frac{T_{12}}{T_{11}} = \frac{T_{12}}{T_0} = T^{12} = 2$$
$$\implies T = 2^{1/12} \approx 1{,}0594 \qquad (2)$$

Từ $(1) \implies T_1 = T_0 T, \implies T_2 = T_1 T = T_0 T^2 \implies T_3 = T_0 T^3, \dots, \implies T_n = T_0 T^n$:
$$T_n \approx T_0 \cdot 1{,}0594^n \qquad (3)$$

Từ $(3)$ ta thấy tần số các nốt nhạc là các số hạng của một cấp số nhân có số hạng tổng quát là $T_n \approx T_0 \cdot 1{,}0594^n$ và $(3)$ là công thức tính tần số của bất cứ nốt nhạc nào với $T_0$ là tần số đã biết của nốt nhạc đầu tiên.

Dưới đây là bảng tính gần đúng với nốt **Là** đầu tiên có $T_0 = 220\,\text{Hz}$ (Quãng 8 **là–la**):

| Âm số | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tên nốt | **là** | **là#** | **si** | **đô** | **đô#** | **rê** | **rê#** | **mi** | **fa** | **fa#** | **son** | **son#** | **la** |
| Tần số (Hz) | 220 | 233 | 247 | 262 | 277 | 294 | 311 | 330 | 349 | 370 | 392 | 415 | 440 |

Với các nốt nhạc ở quãng 8 cao, ta nhân đôi tần số của nốt nhạc cùng tên ở quãng 8 kề trước nó, ở quãng 8 thấp thì chia đôi.

Ví dụ: Đô: $262\,\text{Hz} \implies \begin{cases} \text{Đố}: 262 \cdot 2 = 524\,\text{Hz} \\ \text{Đồ}: 262 : 2 = 131\,\text{Hz}. \end{cases}$

Nếu mới học đàn dây, bạn có được chiếc đồng hồ đo tần số âm thì bạn khỏi lo việc lên dây đàn sai hoặc bấm không chuẩn.
