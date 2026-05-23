from enum import Enum
from dataclasses import dataclass, field
from typing import List
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Polygon

class Direction(Enum):
    NORTH = (0, -1)
    NORTH_EAST = (1, -1)
    EAST = (1, 0)
    SOUTH_EAST = (1, 1)
    SOUTH = (0, 1)
    SOUTH_WEST = (-1, 1)
    WEST = (-1, 0)
    NORTH_WEST = (-1, -1)

class Position(Enum):
    TOP_LEFT = (0, 0)
    TOP_CENTER = (1, 0)
    TOP_RIGHT = (2, 0)
    CENTER_LEFT = (0, 1)
    CENTER = (1, 1)
    CENTER_RIGHT = (2, 1)
    BOTTOM_LEFT = (0, 2)
    BOTTOM_CENTER = (1, 2)
    BOTTOM_RIGHT = (2, 2)

@dataclass
class Ligature:
    direction: Direction
    length: int

@dataclass
class CollisionPoint:
    position: Position
    ligatures: List[Ligature] = field(default_factory=list)

@dataclass
class Glyph:
    collisions: List[CollisionPoint] = field(default_factory=list)

# New code to calculate midpoints and render

# New code to calculate midpoints and render
def get_ligature_midpoint(collision_point: CollisionPoint, ligature: Ligature):
    """Calculate the midpoint of a ligature from its collision point."""
    start_x, start_y = collision_point.position.value
    dir_x, dir_y = ligature.direction.value
    
    # End point of the ligature
    end_x = start_x + dir_x * ligature.length
    end_y = start_y + dir_y * ligature.length
    
    # Midpoint
    mid_x = (start_x + end_x) / 2
    mid_y = (start_y + end_y) / 2
    
    return (mid_x, mid_y)

def render_glyph(glyph: Glyph, title="Glyph"):
    """Render the glyph with midpoint connections."""
    fig, ax = plt.subplots(figsize=(8, 8))
    
    # Draw grid
    for i in range(4):
        ax.axhline(i, color='lightgray', linewidth=0.5)
        ax.axvline(i, color='lightgray', linewidth=0.5)
    
    # Process each collision point
    for collision in glyph.collisions:
        pos_x, pos_y = collision.position.value
        
        # Draw collision point
        ax.plot(pos_x, pos_y, 'ro', markersize=8, zorder=3)
        
        # Draw all ligatures from this collision point
        for ligature in collision.ligatures:
            dir_x, dir_y = ligature.direction.value
            end_x = pos_x + dir_x * ligature.length
            end_y = pos_y + dir_y * ligature.length
            ax.plot([pos_x, end_x], [pos_y, end_y], 'b-', linewidth=1.5, alpha=0.3)
        
        # Calculate midpoints
        midpoints = [get_ligature_midpoint(collision, lig) for lig in collision.ligatures]
        
        # Draw midpoint markers
        for mid in midpoints:
            ax.plot(mid[0], mid[1], 'go', markersize=5, zorder=2)
        
        # Connect midpoints based on number of ligatures
        if len(midpoints) == 2:
            # Draw line between two midpoints
            ax.plot([midpoints[0][0], midpoints[1][0]], 
                   [midpoints[0][1], midpoints[1][1]], 
                   'k-', linewidth=2, zorder=4)
        elif len(midpoints) == 3:
            # Draw filled triangle
            triangle = Polygon(midpoints, closed=True, 
                             facecolor='black', edgecolor='black', 
                             linewidth=2, zorder=4)
            ax.add_patch(triangle)
        elif len(midpoints) == 4:
            print("golf")
            # Draw filled rectangle
            triangle = Polygon(midpoints, closed=True, 
                             facecolor='black', edgecolor='black', 
                             linewidth=2, zorder=4)
            ax.add_patch(triangle)
    
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(-0.5, 2.5)
    ax.set_aspect('equal')
    ax.invert_yaxis()  # Invert Y axis so (0,0) is top-left
    ax.set_title(title, fontsize=16)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    
    plt.tight_layout()
    plt.savefig(f"./{title}.png", dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"Glyph rendered and saved to ./{title}.png")
