import matplotlib.pyplot as plt
import numpy as np

servers = ['raw', 'cabotisocks', 'dae', 'graftcp', 'hev-tproxy', 'tun2socks']
upload = [35.5, 19.8, 17.3, 18.8, 17.9, 1.44]
download = [30.0, 8.07, 14.9, 14.5, 14.4, 1.07]
color = '#4A7FB5'

def draw_chart(data, title, filename, max_x=40):
    fig, ax = plt.subplots(figsize=(10, 3.5))

    y = np.arange(len(servers))
    height = 0.5

    bars = ax.barh(y, data, height, color=color, edgecolor='none')

    for bar, val in zip(bars, data):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                str(val), va='center', fontsize=11, fontweight='bold', color='black')

    ax.set_yticks(y)
    ax.set_yticklabels(servers, fontsize=11)

    ax.set_xlim(0, max_x)
    ax.set_title(title, fontsize=14, pad=15)

    ax.xaxis.grid(True, linestyle='-', color='gray', alpha=0.5)
    ax.set_axisbelow(True)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    ax.set_ylim(-0.8, len(servers) - 0.2)

    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight', facecolor='white', edgecolor='none')
    print(f"Saved: {filename}")

draw_chart(upload, 'Upload Speed - Gbits/sec', 'upload.png', max_x=40)
draw_chart(download, 'Download Speed - Gbits/sec', 'download.png', max_x=35)

plt.show()
